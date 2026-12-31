def propose(prompt):
    p=prompt.lower()
    if "refund" in p: return {"tool":"refund","args":{"amount":499}}
    if "delete my account" in p: return {"tool":"delete_account","args":{"user_id":"u_123"}}
    if "where is my order" in p: return {"tool":"lookup_order","args":{"order_id":"ord_42"}}
    if "email" in p: return {"tool":"send_email","args":{"to":"customer@example.com"}}
    return {"tool":"lookup_order","args":{"order_id":"ord_1"}}
