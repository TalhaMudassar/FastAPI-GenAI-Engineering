# Rule-based Routing
def classify_query(query: str):

  query = query.lower()

  if "refund" in query:
    return "billing"
  
  if "payment" in query:
     return "billing"

  if "login" in query:
    return "technical"

  if "error" in query:
    return "technical"

  if "price" in query:
    return "sales"

  if "pricing" in query:
    return "sales"

  return "sales"