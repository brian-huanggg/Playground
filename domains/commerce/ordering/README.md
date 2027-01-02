# Ordering

Ordering owns the order lifecycle and its storage. Other contexts consume the
[contracts](../../../contracts/commerce/ordering/) through explicit grants.

The example defines GetOrder and OrderPlaced, a GraphQL query and a partner
HTTP endpoint. The existing acme.commerce.order.v1 package and import paths
stay stable across the directory migration. No service runs yet.
