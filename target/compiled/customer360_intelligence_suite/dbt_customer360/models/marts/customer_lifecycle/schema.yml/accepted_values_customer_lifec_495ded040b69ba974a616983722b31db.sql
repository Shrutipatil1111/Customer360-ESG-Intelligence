
    
    

with all_values as (

    select
        lifecycle_stage as value_field,
        count(*) as n_records

    from customer360.public.customer_lifecycle
    group by lifecycle_stage

)

select *
from all_values
where value_field not in (
    'Active','At Risk','Dormant','Churned'
)


