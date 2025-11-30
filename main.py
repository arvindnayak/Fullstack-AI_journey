from typing import List, Optional   
from pydantic import BaseModel  ,Field
from datetime import datetime
from dataclasses import dataclass



class User(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool = True
    created_at: datetime= Field(default_factory=datetime.now)

class UserProfile():
    def __init__(self):
        self.users:List[User] = []

    def add_user(self, id: int, username: str, email: str) -> User:
        u=User(id=id, username=username, email=email)
        self.users.append(u)
        return u
    def get_user(self, user_id: int) -> Optional[User]:
        for user in self.users:
            if user.id == user_id:
                return user
        return None
    def display_users(self) -> List[User]:
        return self.users
    def delete_user(self, user_id: int) -> bool:
        
        for i, user in enumerate(self.users):
            if user.id == user_id:
                del self.users[i]
                return True
        print("User not found")
        
        return False
# Example usage
if __name__ == "__main__":
    profile = UserProfile()
    profile.add_user(1, "john_doe", "abc,@example.com")
    profile.add_user(2, "jane_doe", "kdfj@example.com")
    print(profile.display_users())
    print(profile.get_user(1))
    profile.delete_user(2)
    print(profile.display_users())



    