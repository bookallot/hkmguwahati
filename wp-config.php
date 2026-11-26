<?php

define( 'WP_CACHE', true );

define( 'ITSEC_ENCRYPTION_KEY', 'bkJsOS1uaE0+ZjR8dnFRe3ZNTzledHNhZU5JQFNNPH0mWEUjZHlxRHx9eG80RHhobCVjPXA5LmlNcDpsZnBsPw==' );

/**
 * The base configuration for WordPress
 *
 * The wp-config.php creation script uses this file during the
 * installation. You don't have to use the web site, you can
 * copy this file to "wp-config.php" and fill in the values.
 *
 * This file contains the following configurations:
 *
 * * MySQL settings
 * * Secret keys
 * * Database table prefix
 * * ABSPATH
 *
 * @link https://wordpress.org/support/article/editing-wp-config-php/
 *
 * @package WordPress
 */
// ** MySQL settings - You can get this info from your web host ** //
/** The name of the database for WordPress */
define( 'DB_NAME', 'u389910476_6GdSf' );
/** MySQL database username */
define( 'DB_USER', 'u389910476_Qm2hp' );
/** MySQL database password */
define( 'DB_PASSWORD', 'pV8oxcoBBq' );
/** MySQL hostname */
define( 'DB_HOST', '127.0.0.1' );
/** Database Charset to use in creating database tables. */
define( 'DB_CHARSET', 'utf8' );
/** The Database Collate type. Don't change this if in doubt. */
define( 'DB_COLLATE', '' );
/**
 * Authentication Unique Keys and Salts.
 *
 * Change these to different unique phrases!
 * You can generate these using the {@link https://api.wordpress.org/secret-key/1.1/salt/ WordPress.org secret-key service}
 * You can change these at any point in time to invalidate all existing cookies. This will force all users to have to log in again.
 *
 * @since 2.6.0
 */
define( 'AUTH_KEY',          'iS?Go-:2^U{K9|0s~&9ml4<MdlpQms9?J4tgQ!KB3RSINY;Q!5iQ?<knwd{J8:o-' );
define( 'SECURE_AUTH_KEY',   'dxX#YYQ:IKQ%DP~&(|JA&qwPV*@%4z$2eN8#/DfK[<.$VGpuAZ0txkeIz}XZ$O2*' );
define( 'LOGGED_IN_KEY',     '7Pb$@*&0U*P:5btQTc]:(!xH)6$,gSyKSX[P*YEK :$xL>/X$_[@(n1 _LySLUZg' );
define( 'NONCE_KEY',         'ts<>kkH9vh<a*LG)w*/u_ a/}?<Az[|6vQpHr#W[4Q<[l|v&)E-0Cgze.t+}%yA.' );
define( 'AUTH_SALT',         'eR.u=mdo{4HU;M;eg,+8kWG@kh-!289!R}*D8[_`(We<h!vDT4>>TU3X9OKEr!pd' );
define( 'SECURE_AUTH_SALT',  'g+?En}zNO{Ji@LJYb0>>XIJ=vP`_<nME`6747M]W/~Th(XbU<!|/v;E1d|vgq-Jn' );
define( 'LOGGED_IN_SALT',    'I^_$7]k!{%lx+DzA&{bP.sVT`:~]<1&{m9&)N8ewOK7XJ.5esEglw%9J4f+~X$_;' );
define( 'NONCE_SALT',        'c{]Fxj06Dm*GPDe#ZWug[!A!=J-Y*d^RTx]a2K9kh|YDD@nZmxXkiWA99^p=?0mv' );
define( 'WP_CACHE_KEY_SALT', '1tb2[a{OV~C_$c=vA:DA~m0ROf8&t)6trYP{M}J7_#c4l?jJ~)7]&K;1yX7u@nQP' );
/**
 * WordPress Database Table prefix.
 *
 * You can have multiple installations in one database if you give each
 * a unique prefix. Only numbers, letters, and underscores please!
 */
$table_prefix = 'wp_';
define( 'WP_AUTO_UPDATE_CORE', true );
define( 'FS_METHOD', 'direct' );
/* That's all, stop editing! Happy publishing. */
/** Absolute path to the WordPress directory. */
if ( ! defined( 'ABSPATH' ) ) {
	define( 'ABSPATH', dirname( __FILE__ ) . '/' );
}
/** Sets up WordPress vars and included files. */
require_once ABSPATH . 'wp-settings.php';