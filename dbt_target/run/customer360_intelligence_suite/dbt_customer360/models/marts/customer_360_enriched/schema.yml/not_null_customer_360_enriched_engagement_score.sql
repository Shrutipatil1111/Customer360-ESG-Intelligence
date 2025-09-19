
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select engagement_score
from "customer360"."public"."customer_360_enriched"
where engagement_score is null



  
  
      
    ) dbt_internal_test