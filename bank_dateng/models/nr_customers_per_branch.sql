{{ config(materialized='view') }}

select
    b.branch_id,
    b.branch_name,
    count(distinct a.customer_id) as nr_customers
from {{ ref('accounts') }} as a
left join {{ ref('branches') }} as b
    on a.branch_id = b.branch_id
group by
    b.branch_id,
    b.branch_name
order by b.branch_id asc