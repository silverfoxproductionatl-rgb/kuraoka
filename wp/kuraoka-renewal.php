<?php
/**
 * Plugin Name: Kuraoka Renewal (card design)
 * Description: Preview mode: only logged-in administrators see the new design until it is switched public. Shows the new card-based design on the clinic's existing URLs. Keeps WordPress's own <title> and head output (wp_head), so URLs and page titles do not change. Add ?classic=1 to any URL to see the old design. Deactivate to switch back completely.
 * Author: Silver Fox Production ATL, Inc.
 * Version: 1.3.0
 */
if (!defined('ABSPATH')) exit;

const KR_RENEWAL_SOURCE = 'https://silverfoxproductionatl-rgb.github.io/kuraoka/wp/data.json';

function kr_renewal_path() {
	$path = strtok($_SERVER['REQUEST_URI'] ?? '/', '?');
	$home = trailingslashit((string) parse_url(home_url('/'), PHP_URL_PATH));
	if ($home !== '/' && strpos($path, $home) === 0) $path = '/' . substr($path, strlen($home));
	return trailingslashit(rawurldecode($path));
}

add_action('template_redirect', function () {
	if (is_admin() || wp_doing_ajax() || is_feed() || (defined('REST_REQUEST') && REST_REQUEST)) return;
	if (isset($_GET['classic']) || isset($_GET['elementor-preview']) || is_preview()) return;
	$data = get_option('kr_renewal_data');
	if (!is_array($data) || empty($data['pages'])) return;
	if (!get_option('kr_renewal_public') && !current_user_can('manage_options')) return; // preview: admins only
	$path = kr_renewal_path();
	if (empty($data['pages'][$path])) return;

	if (!empty($data['titles'][$path])) { // English pages that have no WordPress page of their own
		global $wp_query;
		if ($wp_query) $wp_query->is_404 = false;
		$kr_title = $data['titles'][$path];
		add_filter('pre_get_document_title', function () use ($kr_title) { return $kr_title; }, 99);
	}
	if (!empty($data['head'][$path])) { // meta description, social cards, ja/en language pairs, structured data
		$kr_head = $data['head'][$path];
		add_action('wp_head', function () use ($kr_head) { echo $kr_head; }, 2);
	}
	show_admin_bar(false);
	remove_action('wp_head', 'wp_custom_css_cb', 101);
	$drop = function () { global $wp_styles; if ($wp_styles) foreach ((array) $wp_styles->queue as $h) wp_dequeue_style($h); };
	add_action('wp_enqueue_scripts', $drop, 9999);
	add_action('wp_print_styles', $drop, 9999);
	add_action('wp_print_footer_scripts', $drop, 1);

	status_header(200);
	header('Content-Type: text/html; charset=UTF-8');
	?><!DOCTYPE html>
<html <?php if (!empty($data['lang'][$path])) echo 'lang="' . esc_attr($data['lang'][$path]) . '"'; else language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<?php wp_head(); ?>
<style id="kr-renewal-css"><?php echo $data['css']; ?></style>
</head>
<body class="kr-renewal">
<?php echo $data['pages'][$path]; ?>
<script id="kr-renewal-js"><?php echo $data['js']; ?></script>
<?php wp_footer(); ?>
</body>
</html><?php
	exit;
}, 1);

add_action('admin_menu', function () {
	add_management_page('Kuraoka Renewal', 'Kuraoka Renewal', 'manage_options', 'kr-renewal', function () {
		$d = get_option('kr_renewal_data');
		echo '<div class="wrap"><h1>Kuraoka Renewal</h1>';
		if (isset($_GET['done'])) echo '<div class="notice notice-success"><p>Imported.</p></div>';
		if (isset($_GET['err'])) echo '<div class="notice notice-error"><p>Import failed: ' . esc_html(wp_unslash($_GET['err'])) . '</p></div>';
		echo '<p>' . (is_array($d) ? count($d['pages']) . ' pages loaded (version ' . esc_html($d['version']) . '): ' . esc_html(implode('  ', array_keys($d['pages']))) : 'No design data loaded yet.') . '</p>';
		echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '"><input type="hidden" name="action" value="kr_import">';
		wp_nonce_field('kr_import');
		submit_button('Import / update design from GitHub');
		echo '</form>';
		$pub = (bool) get_option('kr_renewal_public');
		echo '<h2>Visibility</h2><p>Now: <strong>' . ($pub ? 'PUBLIC – everyone sees the new design' : 'PREVIEW – only logged-in administrators see the new design') . '</strong></p>';
		echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '"><input type="hidden" name="action" value="kr_toggle">';
		wp_nonce_field('kr_toggle');
		submit_button($pub ? 'Switch back to preview (admins only)' : 'Make the new design public', $pub ? 'secondary' : 'primary');
		echo '</form><p>Old design on any page: add <code>?classic=1</code> to the URL. To switch back completely, deactivate this plugin/snippet.</p></div>';
	});
});

add_action('admin_post_kr_toggle', function () {
	if (!current_user_can('manage_options')) wp_die('Not allowed');
	check_admin_referer('kr_toggle');
	update_option('kr_renewal_public', get_option('kr_renewal_public') ? 0 : 1, false);
	wp_safe_redirect(admin_url('tools.php?page=kr-renewal'));
	exit;
});

add_action('admin_post_kr_import', function () {
	if (!current_user_can('manage_options')) wp_die('Not allowed');
	check_admin_referer('kr_import');
	$r = wp_remote_get(KR_RENEWAL_SOURCE . '?t=' . time(), array('timeout' => 40));
	$j = is_wp_error($r) ? null : json_decode(wp_remote_retrieve_body($r), true);
	if (!is_array($j) || empty($j['pages'])) {
		wp_safe_redirect(admin_url('tools.php?page=kr-renewal&err=' . rawurlencode(is_wp_error($r) ? $r->get_error_message() : 'bad data')));
		exit;
	}
	update_option('kr_renewal_data', $j, false);
	wp_safe_redirect(admin_url('tools.php?page=kr-renewal&done=1'));
	exit;
});

// English pages that have no WordPress page of their own: list them in the WordPress sitemap (/wp-sitemap.xml)
add_action('init', function () {
	if (!function_exists('wp_register_sitemap_provider') || !class_exists('WP_Sitemaps_Provider')) return;
	if (!get_option('kr_renewal_public')) return;
	if (!class_exists('KR_EN_Sitemap')) {
		class KR_EN_Sitemap extends WP_Sitemaps_Provider {
			public function __construct() { $this->name = 'kren'; $this->object_type = 'kren'; }
			public function get_url_list($page_num, $object_subtype = '') {
				$d = get_option('kr_renewal_data'); $out = array();
				foreach ((array) ($d['lang'] ?? array()) as $p => $l) if (strpos($p, '/en/') === 0) $out[] = array('loc' => home_url($p));
				return $out;
			}
			public function get_max_num_pages($object_subtype = '') { return 1; }
		}
	}
	wp_register_sitemap_provider('kren', new KR_EN_Sitemap());
});
