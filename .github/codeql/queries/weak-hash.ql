/**
* @name Weak hash used for an identity reference
* @description MD5 is not collision resistant and must not be used to derive
*              a reference that identifies a consignment. 
* @kind problem
* @problem.severity error
* @security-severity 7.5
* @precision high 
* @id py/wharf/weak-identify-hash
* @tags security
*/

import python

from Call call, Attribute attr
where
  call.getFunc() = attr and
  attr.getName() = "md5"
select call, "MD5 is used to derive an identity reference; use sha256."
