{{ config(materialized='table') }}

SELECT
    o.order_id,
    o.customer_id,
    o.order_status,
    o.order_purchase_timestamp,
    o.order_approved_at,
    o.order_delivered_carrier_date,
    o.order_delivered_customer_date,
    o.order_estimated_delivery_date,
    COALESCE(oi.total_items, 0) AS total_items,
    COALESCE(oi.total_sales, 0) AS total_sales,
    COALESCE(oi.total_freight, 0) AS total_freight,
    COALESCE(pay.total_payment_value, 0) AS total_payment_value,
    COALESCE(pay.payment_count, 0) AS payment_count,
    pay.payment_methods,
    rev.average_review_score,
    COALESCE(rev.review_count, 0) AS review_count
FROM {{ ref('stg_orders') }} o
LEFT JOIN (
    SELECT
        order_id,
        COUNT(*) AS total_items,
        SUM(price) AS total_sales,
        SUM(freight_value) AS total_freight
    FROM {{ ref('stg_order_items') }}
    GROUP BY order_id
) oi
    ON o.order_id = oi.order_id
LEFT JOIN {{ ref('int_order_payments') }} pay
    ON o.order_id = pay.order_id
LEFT JOIN {{ ref('int_order_reviews') }} rev
    ON o.order_id = rev.order_id