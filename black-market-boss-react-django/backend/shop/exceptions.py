from rest_framework.views import exception_handler
def api_exception_handler(exc,context):
 response=exception_handler(exc,context)
 if response is not None and isinstance(response.data,dict):
  detail=response.data.get('detail')
  response.data={'error':str(detail)} if detail else {'error':'Validation failed.','fields':response.data}
 return response
