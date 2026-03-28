from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Разрешение: только автор может изменять/удалять объект.
    Остальные могут только читать.
    """
    def has_permission(self, request, view):
        # Для безопасных методов (GET, HEAD, OPTIONS) разрешаем всем
        if request.method in permissions.SAFE_METHODS:
            return True
        # Для небезопасных методов пользователь должен быть аутентифицирован
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        # Для безопасных методов разрешаем всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Проверяем, является ли пользователь автором объекта
        # Учитываем, что у разных моделей поле author может называться по-разному
        if hasattr(obj, 'author'):
            return obj.author == request.user
        
        # Для модели Follow нет поля author, поэтому разрешаем
        # (но доступ к Follow уже ограничен в FollowViewSet)
        return False