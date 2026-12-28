SELECT
    seller_id,
    CAST(seller_zip_code_prefix AS VARCHAR) AS seller_zip_code_prefix,
    LOWER(TRIM(seller_city)) AS seller_city,
    UPPER(TRIM(seller_state)) AS seller_state  
FROM {{ source('olist', 'sellers') }}