
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select recency_score
from customer360.public.customer_segments
where recency_score is null



  
  
      
    ) dbt_internal_test