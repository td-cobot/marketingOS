HELPER='''def~_fc_item_ids(blocks):
~~~~ids=[]
~~~~for~blk~in~blocks:
~~~~~~~~ev,~d=block_event_data(blk)
~~~~~~~~if~not~isinstance(d,~dict):
~~~~~~~~~~~~continue
~~~~~~~~it=d.get("item")
~~~~~~~~if~isinstance(it,~dict)~and~it.get("type")~in~("function_call",~"custom_tool_call"):
~~~~~~~~~~~~ids.append((it.get("id"),~it.get("call_id"),~it.get("name")))
~~~~~~~~resp=d.get("response")
~~~~~~~~if~isinstance(resp,~dict)~and~isinstance(resp.get("output"),~list):
~~~~~~~~~~~~for~it2~in~resp["output"]:
~~~~~~~~~~~~~~~~if~isinstance(it2,~dict)~and~it2.get("type")~in~("function_call",~"custom_tool_call"):
~~~~~~~~~~~~~~~~~~~~ids.append((it2.get("id"),~it2.get("call_id"),~it2.get("name")))
~~~~return~ids


'''
rep("def~inject_stream(rbody,~tool_name,~args_json,~call_id,~item_id):",HELPER+"def~inject_stream(rbody,~tool_name,~args_json,~call_id,~item_id):")
