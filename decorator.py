import time
from functools import wraps
from typing import Callable

def parametrize_deco(func: Callable):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            result = func(*args, **kwargs)
        finally:
            end = time.perf_counter() - start
            print(f"Время выполнения заняло {end}с.")
        return result
    return wrapper


def limit_calls(max_calls: int):
    def decorator(func: Callable):
        calls_left = max_calls  # Локальное состояние для каждой функции

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls_left

            if calls_left <= 0:
                raise RuntimeError(f"Function {func.__name__} exceeded max calls ({max_calls})")

            calls_left -= 1

            start = time.perf_counter()
            try:
                res = func(*args, **kwargs)
                return res
            finally:
                end = time.perf_counter() - start
                print(f"Время выполнения {func.__name__} заняло {end:.3f}с. Осталось попыток: {calls_left}")

        return wrapper

    return decorator


@limit_calls(2)
def sleep_msg(seconds: int):
    time.sleep(seconds)
    return "Все ок"

print(sleep_msg(1))