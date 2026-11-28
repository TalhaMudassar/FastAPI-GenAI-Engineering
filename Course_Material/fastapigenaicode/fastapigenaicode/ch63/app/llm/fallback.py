class FallbackPolicy:
  def should_fallback(self, error: Exception) -> bool:
    
    # Timeout
    if isinstance(error, TimeoutError):
      return True

    # Connection Error
    if isinstance(error, ConnectionError):
      return True

    # Rate Limit Error
    if "rate" in str(error).lower():
      return True

    # Temporary Server Errors
    temporary_errors = [
      "timeout",
      "temporarily unavailable",
      "service unavailable",
      "internal server error",
      "server error",
      "503",
      "502",
      "500",
    ]
    error_message = str(error).lower()
    if any(
      message in error_message for message in temporary_errors
    ):
      True

    # Do not fallback for unknown error
    return False