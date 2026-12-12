#!/usr/bin/env python3
"""Check an Honest add-on against the rules in docs/addons.md.

Usage: check_addon.py <add-on folder> [--hooks docs/stable-hooks.json]

The folder is the plugin itself (it holds <slug>.php). Fails, listing every problem, if the add-on:
  - has no "Honest Add-on:" header, or a slug that's Honest's or NBC's (beacon-, honest-, nbc-);
  - names a function, class, constant or hook of its own without its prefix;
  - uses a beacon_* or honest_* hook or function that isn't on the stable list,
    or fires one of Honest's hooks itself;
  - saves, changes or deletes Honest's or NBC's settings (options or meta named beacon_, honest_, nbc_);
  - holds anything that looks like a token or password.
The same file runs in the template's own checks and in Honest's "Release an add-on".
"""
import json, os, re, sys

def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    folder = os.path.abspath(argv[1])
    hooks_file = argv[argv.index('--hooks') + 1] if '--hooks' in argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stable-hooks.json')
    spec = json.load(open(hooks_file))
    slug = os.path.basename(folder.rstrip('/'))
    prefix = slug.replace('-', '_')
    problems = []

    if not re.match(r'^[a-z0-9][a-z0-9-]{1,48}[a-z0-9]$', slug) or re.match(r'^(beacon|honest|nbc)-', slug):
        problems.append(f'The folder name "{slug}" can\'t be an add-on\'s: lower case, numbers and dashes, not starting beacon-, honest- or nbc-.')
    main_file = os.path.join(folder, slug + '.php')
    if not os.path.isfile(main_file):
        problems.append(f'No main file {slug}/{slug}.php.')
        header = ''
    else:
        header = open(main_file, encoding='utf-8').read(4000)
    for line in ('Plugin Name', 'Version', 'Honest Add-on', 'Requires Plugins'):
        if not re.search(r'^\s*\*?\s*' + line + r':\s*\S', header, re.M):
            problems.append(f'The main file\'s header needs a "{line}:" line.')
    m = re.search(r'Requires Plugins:\s*(.+)', header)
    if m and 'beacon-honest' not in m.group(1):
        problems.append('"Requires Plugins:" must include beacon-honest (Honest Core).')

    stable_hooks = set(spec['hooks'])
    stable_funcs = set(spec['functions'])
    php = {}
    for d, dirs, files in os.walk(folder):
        dirs[:] = [x for x in dirs if x not in ('.git', 'node_modules', 'vendor', 'tests', 'bin', '.github')]
        for f in files:
            path = os.path.join(d, f)
            rel = os.path.relpath(path, folder)
            if f.endswith(('.php', '.js', '.json', '.txt', '.css', '.md')):
                text = open(path, encoding='utf-8', errors='replace').read()
                if re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk_live_[A-Za-z0-9]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY', text):
                    problems.append(f'{rel}: holds something that looks like a token or key. Add-ons never carry secrets.')
                if f.endswith('.php'):
                    php[rel] = re.sub(r'//[^\n]*|#[^\n\[]*|/\*.*?\*/', '', text, flags=re.S)

    for rel, code in php.items():
        for name in re.findall(r'^\s*function\s+&?\s*([A-Za-z_][A-Za-z0-9_]*)\s*\(', code, re.M):
            if not name.lower().startswith(prefix + '_'):
                problems.append(f'{rel}: function {name}() needs the add-on\'s prefix, {prefix}_.')
        for name in re.findall(r'^\s*(?:final\s+|abstract\s+)?class\s+([A-Za-z_][A-Za-z0-9_]*)', code, re.M):
            if not name.lower().startswith(prefix + '_'):
                problems.append(f'{rel}: class {name} needs the add-on\'s prefix ({prefix.title()}_…).')
        for name in re.findall(r"define\(\s*['\"]([A-Za-z0-9_]+)['\"]", code):
            if not name.lower().startswith(prefix + '_'):
                problems.append(f'{rel}: constant {name} needs the add-on\'s prefix, {prefix.upper()}_.')
        for call, hook in re.findall(r"\b(add_filter|add_action|apply_filters|do_action|remove_filter|remove_action|has_filter|has_action)\(\s*['\"]([A-Za-z0-9_/.\-]+)['\"]", code):
            ours = hook.lower().startswith(prefix + '_')
            honest = re.match(r'^(beacon|honest|nbc)[_/-]', hook)
            if call in ('apply_filters', 'do_action'):
                if not ours:
                    problems.append(f'{rel}: {call}(\'{hook}\'): an add-on fires only its own hooks, named {prefix}_….')
            elif honest and hook not in stable_hooks:
                problems.append(f'{rel}: {call}(\'{hook}\') isn\'t on the stable hooks list. Ask Honest for a hook.')
            elif call.startswith('remove_') and honest:
                problems.append(f'{rel}: {call}(\'{hook}\'): an add-on never takes away Honest\'s own work.')
        for fn in re.findall(r'(?<![A-Za-z0-9_>$:])((?:beacon|honest|nbc)_[a-z0-9_]+)\s*\(', code):
            if fn not in stable_funcs and fn != 'honest_addon_slug_ok':
                problems.append(f'{rel}: {fn}() isn\'t on the stable list. Ask Honest for a hook or function.')
        for call, key in re.findall(r"\b(update_option|add_option|delete_option|update_post_meta|add_post_meta|delete_post_meta|update_user_meta|delete_user_meta|set_transient|delete_transient|set_site_transient)\(\s*(?:[^,'\"]+,\s*)?['\"]([A-Za-z0-9_\-]+)['\"]", code):
            if re.match(r'^_?(beacon|honest|nbc)[_-]', key):
                problems.append(f'{rel}: {call}(\'{key}\'): an add-on never changes Honest\'s saved settings. Save under {prefix}_….')
            elif not key.lstrip('_').lower().startswith(prefix):
                problems.append(f'{rel}: {call}(\'{key}\'): save under the add-on\'s own names, {prefix}_….')

    if problems:
        print(f'{slug}: {len(problems)} problem(s)')
        for p in dict.fromkeys(problems):
            print('  - ' + p)
        sys.exit(1)
    print(f'{slug}: follows the add-on rules (stable hooks version {spec["version"]}).')

if __name__ == '__main__':
    main(sys.argv)
