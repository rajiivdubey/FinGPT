from pydantic import BaseModel

class UploadResponse(BaseModel):
    message: str
    file_id: int
    user_id: int
    email: str
    original_filename: str
    stored_filename: str
    file_hash: str
    file_path: str