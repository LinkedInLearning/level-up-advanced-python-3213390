class Calculator:
    def __init__(self, *exceptions):
        self.exceptions = (exceptions)
        self.error = None        
    pass
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, exc_tb):
        if exc_type is None:
            return None
        if issubclass(exc_type, self.exceptions):
            self.error = exc_value
            return True
        else:
            return False