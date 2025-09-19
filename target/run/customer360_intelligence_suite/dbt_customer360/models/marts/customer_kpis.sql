
  
    

  create  table customer360.public.customer_kpis__dbt_tmp
  
  
    as
  
  (
    

with enriched as (
    select * from customer360.public.customer_360_enriched
),

churn as (
    select * from customer360.public.churn_risk
)

select
    e.rfm_segment,
    count(*) as customer_count,
    round(avg(e.engagement_score), 2) as avg_engagement,
    round(avg(e.resolution_rate), 2) as avg_resolution_rate,
    sum(case when e.esg_risk_flag then 1 else 0 end) as esg_risk_count,
    round(avg(c.churn_risk_score), 2) as avg_churn_score,
    sum(case when c.churn_flag then 1 else 0 end) as churned_customers
from enriched e
left join churn c on e.customer_id = c.customer_id
group by e.rfm_segment
order by e.rfm_segment
  );
  