<?php
/**
 * A sample block: it sits in the church's own group in Elementor, takes the section colours
 * like Beacon's own blocks, and reads the church's details. Rename or replace it.
 *
 * @package church-extras
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'elementor/widgets/register',
	function ( $widgets ) {
		if ( ! class_exists( '\Elementor\Widget_Base' ) ) {
			return;
		}

		/** Food Bank: when it's open, in the church's colours. */
		class Church_Extras_Food_Bank extends \Elementor\Widget_Base {
			public function get_name() {
				return 'church-extras-food-bank';
			}
			public function get_title() {
				return 'Food Bank';
			}
			public function get_icon() {
				return 'eicon-heart-o';
			}
			public function get_categories() {
				return array( 'beacon' ); // The church's own group, at the top of Elementor's list.
			}
			public function get_style_depends() {
				return array( 'church-extras' );
			}
			protected function register_controls() {
				$this->start_controls_section( 'content', array( 'label' => 'Food Bank' ) );
				$this->add_control( 'title', array( 'label' => 'Heading', 'type' => \Elementor\Controls_Manager::TEXT, 'default' => 'Food bank: open Thursdays' ) );
				$this->add_control( 'when', array( 'label' => 'When', 'type' => \Elementor\Controls_Manager::TEXT, 'default' => 'Thursdays, 10am to 12 noon' ) );
				$this->add_control( 'text', array( 'label' => 'Text', 'type' => \Elementor\Controls_Manager::TEXTAREA, 'default' => 'Come along, no referral needed. Donations welcome on Sundays.' ) );
				$this->add_control(
					'colour',
					array(
						'label'   => 'Colour',
						'type'    => \Elementor\Controls_Manager::SELECT,
						'default' => 'chalk',
						'options' => beacon_colour_options(),
					)
				);
				$this->end_controls_section();
			}
			protected function render() {
				$s              = $this->get_settings_for_display();
				list( $class, $style ) = beacon_sections_scheme_attrs( $s, 'chalk' );
				$church         = beacon_church();
				echo '<section class="church-extras-fb ' . esc_attr( $class ) . '" style="' . esc_attr( $style ) . '">';
				echo '<div class="church-extras-fb-in">';
				echo '<h2>' . esc_html( $s['title'] ) . '</h2>';
				echo '<p class="church-extras-fb-when">' . esc_html( $s['when'] ) . '</p>';
				echo '<p>' . esc_html( $s['text'] ) . '</p>';
				if ( ! empty( $church['address_short'] ) ) {
					echo '<p class="church-extras-fb-where">' . esc_html( $church['address_short'] ) . '</p>';
				}
				echo '</div></section>';
			}
		}

		$widgets->register( new Church_Extras_Food_Bank() );
	}
);

add_action(
	'wp_enqueue_scripts',
	function () {
		wp_register_style( 'church-extras', CHURCH_EXTRAS_URL . 'assets/block-sample.css', array(), CHURCH_EXTRAS_VERSION );
	}
);
