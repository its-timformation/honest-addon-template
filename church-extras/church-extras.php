<?php
/**
 * Plugin Name: Church Extras
 * Description: Blocks and links made for one church, on top of Honest and Beacon.
 * Version: 0.1.0
 * Honest Add-on: Your Church
 * Requires Plugins: beacon-honest, beacon-core, beacon-sections
 * Requires at least: 6.5
 * Requires PHP: 7.4
 * Author: Your name
 * License: GPL-2.0-or-later
 *
 * Built from the Honest add-on template. The rules are in README.md: use only the hooks and
 * functions on the stable list (tests/stable-hooks.json), give everything this add-on's prefix
 * (church_extras_), and never change Honest's saved settings.
 *
 * @package church-extras
 */

defined( 'ABSPATH' ) || exit;

define( 'CHURCH_EXTRAS_VERSION', '0.1.0' );
define( 'CHURCH_EXTRAS_URL', plugin_dir_url( __FILE__ ) );

/**
 * Stay quiet unless Honest Core is on and offers the hooks this add-on was built for.
 * WordPress also won't switch it on without the plugins in "Requires Plugins".
 */
function church_extras_ready() {
	return defined( 'HONEST_HOOKS_VERSION' ) && 1 === (int) HONEST_HOOKS_VERSION && function_exists( 'beacon_brand' );
}

/** How it shows on Honest Plugins, under "This church's add-ons". */
add_filter(
	'honest_addons',
	function ( $addons ) {
		$addons['church-extras'] = array(
			'line'     => 'Food Bank block',
			'off'      => 'The Food Bank block shows nothing; everything else carries on.',
			'settings' => '', // e.g. 'admin.php?page=church-extras' if the add-on has a settings page.
		);
		return $addons;
	}
);

add_action(
	'plugins_loaded',
	function () {
		if ( church_extras_ready() ) {
			require_once __DIR__ . '/includes/block-sample.php';
		}
	},
	20
);
