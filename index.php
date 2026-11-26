<?php
/**
 * Front to the WordPress application. This file doesn't do much, but it loads
 * wp-blog-header.php which tells WordPress to load the theme.
 *
 * @package WordPress
 */

/**
 * Tells WordPress to load the WordPress theme and output it.
 *
 * @var bool
 */
define( 'WP_USE_THEMES', true );

/** Loads the WordPress Environment and Template */
if ( file_exists( __DIR__ . '/wp-blog-header.php' ) ) {
    require __DIR__ . '/wp-blog-header.php';
} else {
    // Seamless local fallback: If running on a local PHP server before full WP core is unzipped,
    // serve the complete standalone local website.
    if ( file_exists( __DIR__ . '/index.html' ) ) {
        include __DIR__ . '/index.html';
    } else {
        header('Content-Type: text/html; charset=utf-8');
        echo '<!DOCTYPE html><html><head><title>Hare Krishna Mandir Guwahati</title></head><body>';
        echo '<h1>Hare Krishna Mandir Guwahati</h1>';
        echo '<p>WordPress core files are not yet fully unzipped. Please view index.html directly.</p>';
        echo '</body></html>';
    }
}
