with source_orders as (
    select
        order_id,
        customer_id,
        order_date,
        status,
        gross_amount,
        discount_amount,
        cogs_amount,
        updated_at
    from {{ source('erp_raw', 'orders') }}
    where order_id is not null
),

cleaned as (
    select
        cast(order_id as varchar) as order_id,
        cast(customer_id as varchar) as customer_id,
        cast(order_date as date) as order_date,
        lower(trim(status)) as order_status,
        coalesce(gross_amount, 0) as gross_amount,
        coalesce(discount_amount, 0) as discount_amount,
        coalesce(gross_amount, 0) - coalesce(discount_amount, 0) as net_revenue,
        coalesce(cogs_amount, 0) as cogs_amount,
        (coalesce(gross_amount, 0) - coalesce(discount_amount, 0)) - coalesce(cogs_amount, 0) as gross_margin,
        updated_at
    from source_orders
    where lower(trim(status)) not in ('cancelled', 'test')
)

select * from cleaned