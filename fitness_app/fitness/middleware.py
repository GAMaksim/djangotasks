import time


class TimingMiddleware:
    """Har bir so'rovning path'ini va bajarilish vaqtini konsolga chiqaradi."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        duration = time.time() - start
        print(f"[TimingMiddleware] {request.method} {request.path} — {duration:.3f}s")
        return response
