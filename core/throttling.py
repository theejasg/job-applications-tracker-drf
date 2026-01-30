from rest_framework.throttling import UserRateThrottle


class DefaultUserThrottle(UserRateThrottle):
    rate = "10/min"
