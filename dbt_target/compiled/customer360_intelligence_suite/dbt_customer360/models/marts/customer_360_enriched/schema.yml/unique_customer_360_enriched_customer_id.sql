
    
    

select
    customer_id as unique_field,
    count(*) as n_records

from "customer360"."public"."customer_360_enriched"
where customer_id is not null
group by customer_id
having count(*) > 1


