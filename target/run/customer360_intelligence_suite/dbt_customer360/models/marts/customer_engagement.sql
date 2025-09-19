
  
    

  create  table customer360.public.customer_engagement__dbt_tmp
  
  
    as
  
  (
    

with responses as (
    select * from customer360.public.stg_campaign_responses
),

web as (
    select * from customer360.public.stg_web_activity
),

engagement as (
    select
        r.customer_id,
        count(r.response_id) as total_campaign_responses,
        round(avg(r.response_score)::numeric, 2) as avg_response_score,
        count(distinct w.session_id) as web_session_count,
        round(avg(w.session_duration)::numeric, 2)as avg_session_duration,

        case
            when count(r.response_id) >= 10 and avg(w.session_duration) >= 5 then 'High'
            when count(r.response_id) >= 5 then 'Medium'
            else 'Low'
        end as engagement_tier

    from responses r
    left join web w on r.customer_id = w.customer_id
    group by r.customer_id
)

select * from engagement
  );
  