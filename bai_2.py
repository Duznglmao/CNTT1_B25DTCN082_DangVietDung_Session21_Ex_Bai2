"""
Ba phần của JWT là gì?
header, payload và signature được nối với nhau bằng dấu .

Payload của JWT có được mã hóa để che giấu dữ liệu hay không?
Khôn vì payload chỉ được Base64Url encode, ai cũng có thể decode và đọc.

Signature có vai trò gì?
Dùng để xác thực JWT có bị thay đổi hay không và đảm bảo token được tạo bởi bên có secret key.

Điều gì xảy ra nếu người dùng tự sửa trường role trong Payload?
Signature sẽ không còn hợp lệ nên server phải từ chối token. Nếu server chỉ đọc Payload mà không verify Signature, hacker có thể tự sửa role và tạo lỗ hổng phân quyền.


"""

import jwt
from typing import Any
from datetime import datetime, timezone, timedelta

SECRET_KEY = "bcfd2716d68dd5f31da6b2b9a348dabedb7415864fcccf45266a271b73d2417b"
ALGORITHM = "HS256"


def create_access_token(data: dict[str, Any], expires_minutes: int) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)

    to_encode |= {"exp": expire}

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> dict[str, Any]:
    decoded_jwt = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return decoded_jwt


token = create_access_token(
    data={"sub": "student01@gmail.com", "user_id": 1, "role": "student"},
    expires_minutes=30,
)


print(token)
print(decode_access_token(token))
