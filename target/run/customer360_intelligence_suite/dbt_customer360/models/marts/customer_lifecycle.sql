
  
    

  create  table customer360.public.customer_lifecycle__dbt_tmp
  
  
    as
  
  (
    

with transactions as (
    select * from customer360.public.stg_transactions
),

customers as (
    select * from customer360.public.stg_customers
),

lifecycle as (
    select
        c.customer_id,
        min(t.txn_date) as first_transaction_date,
        max(t.txn_date) as last_transaction_date,
        count(*) as total_transactions,
        round(sum(t.amount), 2) as total_spend,
        current_date - min(t.txn_date) as days_since_first,
        current_date - max(t.txn_date) as days_since_last,

        case
            when current_date - max(t.txn_date) <= 30 then 'Active'
            when current_date - max(t.txn_date) <= 90 then 'At Risk'
            when current_date - max(t.txn_date) <= 180 then 'Dormant'
            else 'Churned'
        end as lifecycle_stage

    from customers c
    left join transactions t on c.customer_id = t.customer_id
    group by c.customer_id
)

select * from lifecycle
  );
  