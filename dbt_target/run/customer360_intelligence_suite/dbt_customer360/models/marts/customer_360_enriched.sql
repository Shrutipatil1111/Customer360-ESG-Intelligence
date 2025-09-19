
  
    

  create  table "customer360"."public"."customer_360_enriched__dbt_tmp"
  
  
    as
  
  (
    

with customer_base as (
    select * from "customer360"."public"."customer_360"
)

rfm as (
    select
        customer_id,
        recency_score,
        frequency_score,
        monetary_score,
        rfm_score,
        rfm_segment
    from "customer360"."public"."customer_segments"
)

select
    cb.*,
    rfm.recency_score,
    rfm.frequency_score,
    rfm.monetary_score,
    rfm.rfm_score,
    rfm.rfm_segment
from customer_base cb
left join rfm on cb.customer_id = rfm.customer_id
  );
  