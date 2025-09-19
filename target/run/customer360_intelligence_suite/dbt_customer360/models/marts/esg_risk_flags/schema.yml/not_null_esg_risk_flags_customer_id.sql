
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select customer_id
from customer360.public.esg_risk_flags
where customer_id is null



  
  
      
    ) dbt_internal_test