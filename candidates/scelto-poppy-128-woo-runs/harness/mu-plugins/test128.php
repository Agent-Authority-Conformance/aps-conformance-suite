<?php
/* Local test helper for the #128 run (local Playground only): run WooCommerce's unpaid-order cleanup and backdate an order. */
add_action( 'rest_api_init', function () {
	register_rest_route( 'test128/v1', '/(?P<op>[a-z_]+)', array(
		'methods' => 'POST',
		'permission_callback' => function ( $r ) { return hash_equals( 'REPLACE_WITH_LOCAL_TOKEN', (string) $r->get_header( 'x-test-token' ) ); },
		'callback' => function ( $r ) {
			$op = $r['op'];
			$id = (int) $r->get_param( 'order' );
			if ( 'backdate' === $op ) {
				$o = wc_get_order( $id );
				$t = time() - (int) $r->get_param( 'seconds' );
				$o->set_date_created( $t ); $o->set_date_modified( $t ); $o->save();
				global $wpdb;
				$wpdb->update( $wpdb->posts, array( 'post_modified' => gmdate( 'Y-m-d H:i:s', $t + (int) ( get_option( 'gmt_offset' ) * 3600 ) ), 'post_modified_gmt' => gmdate( 'Y-m-d H:i:s', $t ) ), array( 'ID' => $id ) );
				if ( $wpdb->get_var( "SHOW TABLES LIKE '{$wpdb->prefix}wc_orders'" ) ) { $wpdb->update( $wpdb->prefix . 'wc_orders', array( 'date_updated_gmt' => gmdate( 'Y-m-d H:i:s', $t ), 'date_created_gmt' => gmdate( 'Y-m-d H:i:s', $t ) ), array( 'id' => $id ) ); }
				clean_post_cache( $id );
				return array( 'ok' => true, 'created_via' => wc_get_order( $id )->get_created_via() );
			}
			if ( 'payment_complete' === $op ) {
				$o = wc_get_order( $id );
				$before = $o->get_status();
				$ok = $o->payment_complete( (string) $r->get_param( 'txn' ) );
				return array( 'returned' => $ok, 'before' => $before, 'after' => wc_get_order( $id )->get_status() );
			}
			if ( 'cancel_unpaid' === $op ) {
				wc_cancel_unpaid_orders();
				return array( 'ok' => true, 'hold_minutes' => get_option( 'woocommerce_hold_stock_minutes' ), 'manage_stock' => get_option( 'woocommerce_manage_stock' ) );
			}
			if ( 'info' === $op ) {
				$o = wc_get_order( $id );
				return array( 'status' => $o->get_status(), 'created_via' => $o->get_created_via(), 'date_paid' => $o->get_date_paid() ? $o->get_date_paid()->date( 'c' ) : null, 'transaction_id' => $o->get_transaction_id(), 'payment_method' => $o->get_payment_method(), 'total' => $o->get_total(), 'is_paid' => $o->is_paid(), 'needs_payment' => $o->needs_payment(), 'pay_url' => $o->get_checkout_payment_url(), 'refunded' => $o->get_total_refunded(), 'notes' => array_map( function ( $n ) { return $n->content; }, wc_get_order_notes( array( 'order_id' => $id ) ) ) );
			}
			return new WP_Error( 'unknown', 'unknown op' );
		},
	) );
} );
