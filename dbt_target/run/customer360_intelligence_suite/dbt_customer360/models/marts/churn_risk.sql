
  
    

  create  table "customer360"."public"."churn_risk__dbt_tmp"
  
  
    as
  
  (
    

with base as (
    select
        customer_id,
        first_name,
        last_name,
        age,
        gender,
        location,
        esg_score,
        risk_segment,
        esg_risk_flag,
        engagement_score,
        resolution_rate,
        last_txn_date,
        last_session,
        rfm_score,
        rfm_segment
    from "customer360"."public"."customer_360_enriched"
),

flags as (
    select
        customer_id,
        first_name,
        last_name,
        age,
        gender,
        location,
        esg_score,
        risk_segment,
        esg_risk_flag,
        engagement_score,
        resolution_rate,
        last_txn_date,
        last_session,
        rfm_score,
        rfm_segment,

        -- Signal 1: Inactivity
        case
            when greatest(coalesce(last_txn_date, '1900-01-01'), coalesce(last_session, '1900-01-01')) < current_date - interval '90 days'
            then 1 else 0
        end as inactivity_flag,

        -- Signal 2: Low engagement
        case
            when engagement_score < 10 then 1 else 0
        end as low_engagement_flag,

        -- Signal 3: Support friction
        case
            when resolution_rate < 0.5 then 1 else 0
        end as support_friction_flag
    from base
),

scored as (
    select
        *,
        inactivity_flag + low_engagement_flag + support_friction_flag as churn_risk_score,
        case
            when inactivity_flag + low_engagement_flag + support_friction_flag >= 2 then true
            else false
        end as churn_flag
    from flags
)

select * from scored
  );
  