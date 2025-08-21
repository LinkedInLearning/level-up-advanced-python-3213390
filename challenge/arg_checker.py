
from functools import wraps

def arg_checker(*arg_types):
    def decorator(fn):                # decorator — executed once to produce the wrapper
        @wraps(fn)
        def wrapper(*args, **kwargs): # wrapper — executed at each call: this is the input examiner
            # <-- examiner lives here: check len(args), check types, raise TypeError if needed
            if len(args) != len(arg_types):
                raise TypeError(
                    f"{fn.__name__}() takes {len(arg_types)} positional arguments but {len(args)} were given"
                )
            for i, (arg_in, arg_exp) in enumerate(zip(args, arg_types)):
                if type(arg_in) is not arg_exp:
                    raise TypeError(
                        f"Argument {i} of {fn.__name__} expected {arg_exp.__name__}, got {type(arg_in).__name__}"
                    )

            return fn(*args, **kwargs) # call original only after checks pass
        return wrapper
    return decorator 