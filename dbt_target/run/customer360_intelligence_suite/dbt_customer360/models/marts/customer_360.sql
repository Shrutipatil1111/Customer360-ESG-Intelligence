
  
    

  create  table "customer360"."public"."customer_360__dbt_tmp"
  
  
    as
  
  (
    

with customers as (
    select
        customer_id,
        name,
        split_part(name, ' ', 1) as first_name,
        split_part(name, ' ', 2) as last_name,
        age,
        gender,
        location,
        esg_score,
        risk_segment,
        case when esg_score < 50 then true else false end as esg_risk_flag
    from "customer360"."public"."stg_customers"
),

transactions as (
    select
        customer_id,
        count(*) as txn_count,
        sum(amount) as total_spent,
        max(txn_date) as last_txn_date
    from "customer360"."public"."stg_transactions"
    group by customer_id
),

support as (
    select
        customer_id,
        count(*) as support_tickets,
        count(case when resolution_status = 'resolved' then 1 end) as resolved_tickets
    from "customer360"."public"."stg_support_logs"
    group by customer_id
),

campaigns as (
    select
        customer_id,
        count(*) as campaigns_received,
        count(case when response_flag then 1 end) as campaigns_responded
    from "customer360"."public"."stg_campaign_responses"
    group by customer_id
),

web as (
    select
        customer_id,
        count(*) as sessions,
        sum(session_duration) as total_session_time,
        max(session_start) as last_session
    from "customer360"."public"."stg_web_activity"
    group by customer_id
),

final as (
    select
        c.customer_id,
        c.first_name,
        c.last_name,
        c.age,
        c.gender,
        c.location,
        c.esg_score,
        c.risk_segment,
        c.esg_risk_flag,

        t.txn_count,
        t.total_spent,
        t.last_txn_date,

        s.support_tickets,
        s.resolved_tickets,

        cp.campaigns_received,
        cp.campaigns_responded,

        w.sessions,
        w.total_session_time,
        w.last_session,

        -- Derived metrics
        case
            when s.support_tickets = 0 then null
            else round(s.resolved_tickets::numeric / s.support_tickets, 2)
        end as resolution_rate,

        round(
            coalesce(cp.campaigns_responded, 0) * 1.5 +
            coalesce(w.sessions, 0) * 1.0 +
            coalesce(t.total_spent, 0) * 0.01,
        2) as engagement_score,

        case
            when greatest(coalesce(t.last_txn_date, '1900-01-01'), coalesce(w.last_session, '1900-01-01')) < current_date - interval '90 days'
            then true
            else false
        end as churn_flag,

        -- RFM scoring (simplified)
        case
            when t.last_txn_date >= current_date - interval '30 days' then 3
            when t.last_txn_date >= current_date - interval '90 days' then 2
            else 1
        end +
        case
            when t.txn_count >= 10 then 3
            when t.txn_count >= 5 then 2
            else 1
        end +
        case
            when t.total_spent >= 1000 then 3
            when t.total_spent >= 500 then 2
            else 1
        end as rfm_score

    from customers c
    left join transactions t on c.customer_id = t.customer_id
    left join support s on c.customer_id = s.customer_id
    left join campaigns cp on c.customer_id = cp.customer_id
    left join web w on c.customer_id = w.customer_id
)

select * from final
  );
  