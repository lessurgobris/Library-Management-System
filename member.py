"""Member model class for the Library Management System."""


class Member:
    """Represents a member of the library.
    
    Attributes:
        member_id (str): Unique identifier for the member
        name (str): Name of the member
        email (str): Email address of the member
    """
    
    def __init__(self, member_id, name, email):
        """Initialize a Member object.
        
        Args:
            member_id (str): Unique identifier for the member
            name (str): Name of the member
            email (str): Email address of the member
        """
        self.member_id = member_id
        self.name = name
        self.email = email
    
    def __str__(self):
        """Return string representation of the member.
        
        Returns:
            str: Member information in readable format
        """
        return f"{self.member_id} - {self.name} ({self.email})"
    
    def __repr__(self):
        """Return detailed string representation.
        
        Returns:
            str: Detailed member information
        """
        return f"Member({self.member_id}, '{self.name}', '{self.email}')"
