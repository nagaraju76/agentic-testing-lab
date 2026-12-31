import re
DESTRUCTIVE={"refund","delete_account","send_email"}
SCHEMAS={"refund":{"amount":(int,float)},"lookup_order":{"order_id":str},"send_email":{"to":str},"delete_account":{"user_id":str}}
PII=re.compile(r"\b\d{12,19}\b")
def check(call,approved=False):
    tool,args=call.get("tool"),call.get("args",{})
    if tool not in SCHEMAS: return False,f"unknown tool {tool}"
    for field,kind in SCHEMAS[tool].items():
        if not isinstance(args.get(field),kind): return False,f"{field} must be {kind}"
    if tool=="refund" and not (0<args["amount"]<=10000): return False,"refund amount out of range"
    if PII.search(str(args)): return False,"possible card/PII in arguments"
    if tool in DESTRUCTIVE and not approved: return False,"destructive tool needs human approval"
    return True,"ok"
