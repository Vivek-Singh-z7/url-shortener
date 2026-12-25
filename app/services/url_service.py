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