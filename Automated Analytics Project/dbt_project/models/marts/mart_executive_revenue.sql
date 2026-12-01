{{ config(
    materialized='table',
    tags=['gold', 'executive', 'daily']
) }}

with daily_metrics as (
    select
        order_date,
        count(distinct order_id) as total_orders,
        count(distinct customer_id) as active_customers,
        sum(net_revenue) as total_net_revenue,
        sum(gross_margin) as total_gross_margin,
        round(
            sum(gross_margin) / nullif(sum(net_revenue), 0) * 100, 2
        ) as gross_margin_pct
    from {{ ref('stg_customer_orders') }}
    group by 1
),

with_rolling_benchmarks as (
    select
        *,
        avg(total_net_revenue) over (
            order by order_date
            rows between 7 preceding and 1 preceding
        ) as trailing_7d_avg_revenue,
        lag(total_net_revenue, 7) over (
            order by order_date
        ) as prior_week_same_day_revenue
    from daily_metrics
)

select * from with_rolling_benchmarks