
  
    

  create  table customer360.public.esg_risk_flags__dbt_tmp
  
  
    as
  
  (
    

with flags as (
    select *
    from customer360.public.stg_regulatory_flags
    where flag_type in ('Environmental', 'Social', 'Governance')
),

esg as (
    select
        customer_id,
        round(avg(severity_score)::numeric, 2) as esg_score,

        case
            when avg(severity_score) >= 4.5 then true
            else false
        end as esg_risk_flag,

        case
            when avg(severity_score) >= 4.5 then 'High Risk'
            when avg(severity_score) >= 4.0 then 'Moderate Risk'
            else 'Low Risk'
        end as risk_category

    from flags
    group by customer_id
)

select * from esg
  );
  