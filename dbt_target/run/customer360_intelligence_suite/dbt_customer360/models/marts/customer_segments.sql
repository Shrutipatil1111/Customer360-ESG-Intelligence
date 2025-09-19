
  
    

  create  table "customer360"."public"."customer_segments__dbt_tmp"
  
  
    as
  
  (
    

with base as (
    select
        customer_id,
        max(txn_date) as last_txn_date,
        count(*) as txn_count,
        sum(amount) as total_spent
    from "customer360"."public"."stg_transactions"
    group by customer_id
),

scored as (
    select
        customer_id,

        -- Recency score
        case
            when last_txn_date >= current_date - interval '30 days' then 3
            when last_txn_date >= current_date - interval '90 days' then 2
            else 1
        end as recency_score,

        -- Frequency score
        case
            when txn_count >= 10 then 3
            when txn_count >= 5 then 2
            else 1
        end as frequency_score,

        -- Monetary score
        case
            when total_spent >= 1000 then 3
            when total_spent >= 500 then 2
            else 1
        end as monetary_score
    from base
),

segmented as (
    select
        customer_id,
        recency_score,
        frequency_score,
        monetary_score,
        recency_score + frequency_score + monetary_score as rfm_score,

        case
            when recency_score + frequency_score + monetary_score >= 8 then 'Platinum'
            when recency_score + frequency_score + monetary_score >= 6 then 'Gold'
            when recency_score + frequency_score + monetary_score >= 4 then 'Silver'
            else 'Bronze'
        end as rfm_segment
    from scored
)

select * from segmented
  );
  