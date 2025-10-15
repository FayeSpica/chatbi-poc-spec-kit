"""
SQL验证器

验证SQL语句的安全性，防止危险操作
"""
from fastapi import HTTPException, status


def validate_sql_safety(sql: str) -> None:
    """
    验证SQL安全性
    
    只允许SELECT查询，拒绝所有修改数据的操作
    
    Args:
        sql: SQL语句
        
    Raises:
        HTTPException: 如果SQL不安全
    """
    sql_upper = sql.upper().strip()
    
    # 检查是否是SELECT语句
    if not sql_upper.startswith("SELECT"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只允许SELECT查询"
        )
    
    # 检查危险关键字
    dangerous_keywords = [
        "DROP", "DELETE", "UPDATE", "INSERT", 
        "ALTER", "CREATE", "TRUNCATE", "REPLACE",
        "GRANT", "REVOKE"
    ]
    
    for keyword in dangerous_keywords:
        if keyword in sql_upper:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"检测到不允许的SQL操作: {keyword}"
            )
    
    # 检查注释（可能隐藏恶意代码）
    if "--" in sql or "/*" in sql:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="SQL注释被禁止"
        )

