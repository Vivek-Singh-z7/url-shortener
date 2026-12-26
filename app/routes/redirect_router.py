from fastapi import HTTPException, status, APIRouter
from app.services import url_service
from fastapi.responses import RedirectResponse
from app.services import short_code as code



router = APIRouter(
  tags=["redirect"]
)

@router.get("/{short_code}")
def get_url(short_code : str):
  try:
    if code.chech_code(short_code):
      original_url = url_service.get_original_url(short_code)
      
      if not original_url:
        raise HTTPException(
          status_code=status.HTTP_404_NOT_FOUND,
          detail=f"url doesn't exit on this code {short_code}"
        )
      
      return RedirectResponse(
        url = original_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT
      )
    
  except HTTPException:
    raise
  
  except Exception as err:
      
      print(f"error :{err}")
      
      raise HTTPException(
        status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail=f"Internal Server Error, {err}"
      )
    

