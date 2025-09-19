
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select churn_risk_score
from "customer360"."public"."churn_risk"
where churn_risk_score is null



  
  
      
    ) dbt_internal_test