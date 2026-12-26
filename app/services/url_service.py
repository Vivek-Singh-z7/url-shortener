from app.db.connection import get_connection
from app.services.short_code import get_short_code


def insert_url(url: str) -> list | None:
  try:
    code = get_short_code()
    
    with get_connection() as conn:
      with conn.cursor() as cur:
        print(url)
        print(type(url))
        cur.execute(
          """
          INSERT INTO urls(original_url, short_code)
          VALUES(%s,%s)
          RETURNING id, original_url, short_code
          """, (url, code)
        )
        
        db_response = cur.fetchone()
        
      conn.commit()
        
    if db_response:
      return list(db_response)
    
    else:
      return None
        
  except Exception as err:
    print(f"error : {err}")


def get_original_url(short_code: str) -> str | None:
  try:
    if len(short_code) == 8:
      with get_connection() as conn:
        with conn.cursor() as cur:
          cur.execute(
            """
            UPDATE urls
            SET click_count = click_count + 1
            WHERE short_code = %s
            RETURNING original_url;
            """, (short_code,)
          )
          
          db_response = cur.fetchone()
          
      if db_response:
        return db_response[0]
    
  
    return None

  except Exception as err:
    print(err)
    

def view_original_url(short_code: str) -> dict | None:
  try:
    with get_connection() as conn:
      with conn.cursor() as cur:
        cur.execute(
          """
          SELECT * FROM urls
          WHERE short_code = %s;
          """,(short_code,)
        )

        db_respone = cur.fetchone()
        
    if not db_respone:
      return None
    
    return {
      "id" : db_respone[0],
      "original_url":db_respone[1],
      "short_code": db_respone[2],
      "created_at": db_respone[3],
      "expire_at": db_respone[4],
      "click_count": db_respone[5]
    }
  
  except Exception as err:
    print(err)
      