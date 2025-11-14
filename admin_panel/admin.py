from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import TelegramUser, RequestHistory


@admin.register(TelegramUser)
class TelegramUserAdmin(admin.ModelAdmin):
    list_display = ['telegram_id', 'username', 'first_name', 'last_name', 
                   'created_at', 'last_activity', 'total_requests']
    list_filter = ['created_at', 'last_activity']
    search_fields = ['telegram_id', 'username', 'first_name', 'last_name']
    readonly_fields = ['telegram_id', 'created_at', 'last_activity']
    ordering = ['-last_activity']
    
    fieldsets = (
        ('User Information', {
            'fields': ('telegram_id', 'username', 'first_name', 'last_name')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'last_activity')
        }),
    )
    
    def total_requests(self, obj):
        """Display total number of requests for this user"""
        count = obj.requests.count()
        return format_html(
            '<a href="{}">{} requests</a>',
            reverse('admin:admin_panel_requesthistory_changelist') + f'?user__id__exact={obj.id}',
            count
        )
    total_requests.short_description = 'Total Requests'


@admin.register(RequestHistory)
class RequestHistoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'user_link', 'command', 'city', 'status_icon', 
                   'created_at']
    list_filter = ['command', 'created_at', 'response']
    search_fields = ['user_id', 'username', 'first_name', 'city', 'command']
    readonly_fields = ['user_id', 'username', 'first_name', 'command', 
                      'city', 'response', 'created_at']
    ordering = ['-created_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('User Information', {
            'fields': ('user_id', 'username', 'first_name')
        }),
        ('Request Details', {
            'fields': ('command', 'city', 'response', 'created_at')
        }),
    )
    
    def user_link(self, obj):
        """Create a link to the user"""
        if obj.user:
            url = reverse('admin:admin_panel_telegramuser_change', args=[obj.user.id])
            return format_html('<a href="{}">{}</a>', url, obj.user)
        return f"User {obj.user_id}"
    user_link.short_description = 'User'
    
    def status_icon(self, obj):
        """Display status icon based on response"""
        if obj.response and "successfully" in obj.response.lower():
            return format_html('<span style="color: green;">✅</span>')
        elif obj.response and "not found" in obj.response.lower():
            return format_html('<span style="color: red;">❌</span>')
        return format_html('<span style="color: gray;">➖</span>')
    status_icon.short_description = 'Status'
    
    def has_add_permission(self, request):
        """Disable adding new records from admin"""
        return False
    
    def has_change_permission(self, request, obj=None):
        """Disable editing records from admin"""
        return False


# Customize admin site
admin.site.site_header = "Weather Bot Administration"
admin.site.site_title = "Weather Bot Admin"
admin.site.index_title = "Welcome to Weather Bot Administration Panel"

