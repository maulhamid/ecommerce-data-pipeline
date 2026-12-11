SELECT
    order_id,
    COUNT(*) AS review_count,
    AVG(review_score) AS average_review_score,
    MIN(review_score) AS min_review_score,
    MAX(review_score) AS max_review_score,
    MAX(review_creation_date) AS latest_review_date
FROM {{ ref('stg_order_reviews') }}
GROUP BY order_id
