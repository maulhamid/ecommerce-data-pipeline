SELECT
    oi.order_id,
    oi.order_item_id,
    oi.product_id,
    oi.seller_id,
    oi.shipping_limit_date,
    o.customer_id,
    o.order_status,
    o.order_purchase_timestamp,
    o.order_delivered_customer_date,
    p.product_category_name,
    pct.product_category_name_english,
    p.product_weight_g,
    s.seller_city,
    s.seller_state,
    oi.price,
    oi.freight_value,
    oi.price + oi.freight_value AS total_item_value
FROM {{ ref('stg_order_items') }} oi
LEFT JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id
LEFT JOIN {{ ref('stg_products') }} p
    ON oi.product_id = p.product_id
LEFT JOIN {{ ref('stg_product_category_name_translation') }} pct
    ON p.product_category_name = pct.product_category_name
LEFT JOIN {{ ref('stg_sellers') }} s
    ON oi.seller_id = s.seller_id
