from fastapi import HTTPException, status, APIRouter
from app.schemas.url import URLCreate
from app.schemas.url import URLResponse
from app.services import url_service
from app.services import short_code as code


router = APIRouter(
  prefix="/urls",
  tags=["URLS"]
)



@router.post("/", response_model=URLResponse, status_code=status.HTTP_201_CREATED)
def create_url(url: URLCreate):
  
  original_url = str(url.original_url)
  
  try:
    response =  url_service.insert_url(original_url)
    
    if not response:
      raise HTTPException(
        status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="URL Creation Failed"
      )
      
    else:
      return {
        "id": response[0],
        "original_url": response[1],
        "short_code": response[2]
      }
  except HTTPException:
    raise
  
  except Exception as err:
    
    print(f"error :{err}")
    
    raise HTTPException(
      status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail=f"Internal Server Error, {err}"
    )
  
  

@router.get("/view/{short_code}")
def view_original_url_by_code(short_code: str):
  try:
    if code.chech_code(short_code):
      response = url_service.view_original_url(short_code)

      if not response:
        raise HTTPException(
          status_code=status.HTTP_404_NOT_FOUND,
          detail="url not found"
        )
    
      return response
  
  except HTTPException:
    raise

  except Exception as err:
    print(f"error : {err}")
    raise HTTPException(
      status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail=f"Internal Server Error, {err}"
    )
    

@router.delete("/{short_code}")
def delete_url(short_code : str):
  try:
    if code.chech_code(short_code):
      response = url_service.del_url_by_code(short_code)
      
      if not response:
        raise HTTPException(
          status_code=status.HTTP_404_NOT_FOUND,
          detail="not found"
        )
    
      return {
        "message": "url deleted successfully",
        "ditail": response
      }

  except HTTPException:
    raise
  
  except Exception as err:
    print(f"error : {err}")
    
    raise HTTPException(
      status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail=f"Internal Server Error, {err}"
    )