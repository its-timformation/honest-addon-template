# Honest add-on template

An add-on adds something one church needs to its Honest website, without copying the platform. Every church runs the same Honest and Beacon plugins, updated for everyone. An add-on is a small plugin of its own that sits on top: a block of its own, or a link to a system only that church uses.

**Do you need one?**
- **No**, if it's a setting, a page, a colour or some words: that's the church's own content, in its site.
- **No**, if other churches would want it too: ask Honest to add it for everyone.
- **Yes**, if it's only for this church and needs code.

## Five steps

1. Copy this template into a new repository, named for the church (for example `hillside-extras`).
2. Run `bin/rename hillside-extras "Hillside Extras" "Hillside Chapel"` to give it its name and prefix.
3. Build what it needs, using only the hooks and functions on the stable list (`tests/stable-hooks.json`). The Food Bank block in `includes/block-sample.php` shows the way: it sits in the church's own group in Elementor and takes the section colours.
4. Run the checks: `python3 tests/check_addon.py hillside-extras`. They also run on every push.
5. Raise the `Version:` line, push a tag such as `v0.1.0`, and ask Honest to release it. Honest checks it and puts it on Honest Updates; the church's site picks it up within the hour, and it shows on Honest Plugins under "This church's add-ons".

## The rules

- Never edit or copy an Honest or Beacon plugin. If something's missing, ask Honest for a hook.
- Use only the hooks and functions on the stable list. Fire only your own hooks.
- Give everything the add-on's own prefix (`hillside_extras_`, `Hillside_Extras_`, `HILLSIDE_EXTRAS_`), never `beacon_`, `honest_` or `nbc_`.
- Save settings under the add-on's own names, and never change Honest's saved settings.
- Draw with the section colours (`--b-bg`, `--b-fg`, `--b-muted`, `--b-line`, `--b-card`) and the brand's tokens (`--beacon-*`), so the add-on follows the church's brand.
- No passwords, keys or tokens in the add-on, ever.

## The stable list

Listed hooks and functions change only with a new hooks version, after two releases with a notice. Anything not listed can change in any release. `HONEST_HOOKS_VERSION` says which version a site has; the template stays quiet if it isn't the one it was built for.

| Hook | Kind | Use it to |
|---|---|---|
| `honest_addons` | filter | Describe the add-on on Honest Plugins: a line, what stops if it's off, its settings page |
| `beacon_brand_default_record` | filter | Give a church a starting palette, type or logo |
| `beacon_brand_saved` | action | Do something when the church saves its brand |
| `beacon_font_faces` | filter | Add the church's own font files |
| `beacon_church_default` | filter | Fill in details the church hasn't typed yet |
| `beacon_page_descriptions` | filter | Set search descriptions for the add-on's pages |
| `beacon_share_map` | filter | Give its pages their own share pictures |
| `beacon_search_types` | filter | Include its own kinds of post in site search |
| `beacon_placeholder_scene` | filter | Choose which placeholder picture a block shows |
| `beacon_admin_jobs` | filter | Add a button to the dashboard's usual jobs |
| `beacon_admin_lines` | filter | Add the church's own lines to the sign-in panel |
| `beacon_wo_changed` | action | Do something when the calendar's dates change |

| Function | Gives back |
|---|---|
| `beacon_brand()` | The church's brand record: palette, look and corners |
| `beacon_tokens()` | The `--beacon-*` values |
| `beacon_church()` | Name, address, times and contacts. Read `address_short` and the contact lines, which work whether the church uses set boxes or writes its details freeform |
| `beacon_logo()` | The church's logo, for light or dark |
| `beacon_colour_options()` | The section colours a block can offer |
| `beacon_sections_scheme_attrs()` | The section's colour class and style, for a block that takes the section colours |
| `beacon_sm_talks()` | The church's talks |
| `beacon_wo_source()` | Where What's On reads its dates from |

Blocks go in the church's own group in Elementor (category `beacon`), at the top of the list. They can also be dropped into a Beacon Card, which lines them up with the Basics.

## Licence

GPL-2.0-or-later, like WordPress and Honest's plugins.
