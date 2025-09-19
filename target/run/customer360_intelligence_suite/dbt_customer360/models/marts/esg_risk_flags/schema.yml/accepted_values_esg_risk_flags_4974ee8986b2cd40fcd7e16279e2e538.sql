
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    

with all_values as (

    select
        risk_category as value_field,
        count(*) as n_records

    from customer360.public.esg_risk_flags
    group by risk_category

)

select *
from all_values
where value_field not in (
    'High Risk','Moderate Risk','Low Risk'
)



  
  
      
    ) dbt_internal_test