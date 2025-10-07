"""Route definitions and registration."""

from src.router.router import Router

# Route path constants
LOGIN_ROUTE = "/login"
MAIN_ROUTE = "/main"
RENDER_JOBS_ROUTE = "/jobs"
ANALYSIS_ROUTE = "/analysis"
MY_UPLOADS_ROUTE = "/uploads"
MY_DOWNLOADS_ROUTE = "/downloads"
ACCOUNT_ROUTE = "/account"
SETTINGS_ROUTE = "/settings"
SOFTWARE_CONFIG_ROUTE = "/settings/software-config"

# User menu routes
PROFILE_ROUTE = "/profile"
BALANCE_ROUTE = "/balance"
SUB_ACCOUNT_ROUTE = "/sub-accounts"
VERIFICATION_ROUTE = "/verification"
SECURITY_ROUTE = "/security"

# Info routes
FIRST_CHARGE_ROUTE = "/first-charge"
CUSTOMER_SERVICE_ROUTE = "/customer-service"
NOTIFICATION_ROUTE = "/notifications"


def register_routes(router: Router) -> None:
    """
    Register all application routes with the router.

    Args:
        router: Router instance to register routes with.

    Note:
        View classes will be imported and registered as they are implemented.
        This function will be updated incrementally during development.
    """
    # Import view classes
    from src.views.screens.analysis_screen import AnalysisScreen
    from src.views.screens.my_downloads_screen import MyDownloadsScreen
    from src.views.screens.my_uploads_screen import MyUploadsScreen
    from src.views.screens.render_jobs_screen import RenderJobsScreen
    from src.views.screens.login_screen import LoginScreen
    from src.views.screens.profile_screen import ProfileScreen
    from src.views.screens.balance_screen import BalanceScreen
    from src.views.screens.info_screen import (
        InfoScreen,
        FirstChargeScreen,
        CustomerServiceScreen,
        NotificationScreen,
    )

    # Register main routes
    router.register(LOGIN_ROUTE, LoginScreen)
    router.register(MAIN_ROUTE, RenderJobsScreen)
    router.register(ANALYSIS_ROUTE, AnalysisScreen)
    router.register(MY_UPLOADS_ROUTE, MyUploadsScreen)
    router.register(RENDER_JOBS_ROUTE, RenderJobsScreen)
    router.register(MY_DOWNLOADS_ROUTE, MyDownloadsScreen)

    # Register user menu routes
    router.register(PROFILE_ROUTE, ProfileScreen)
    router.register(BALANCE_ROUTE, BalanceScreen)
    router.register(SUB_ACCOUNT_ROUTE, lambda parent=None, **kwargs: InfoScreen("子账号管理", """
<h3 style="color: #00d4aa;">👥 子账号管理</h3>

<p style="margin-top: 20px;"><b>功能包括：</b></p>
<ul style="line-height: 2.5;">
    <li><b>增加子账号</b> - 为团队成员创建独立账号</li>
    <li><b>删除子账号</b> - 移除不再使用的子账号</li>
    <li><b>冻结子账号</b> - 临时禁用子账号权限</li>
    <li><b>费用统计</b> - 查看每个子账号的消费明细</li>
    <li><b>任务统计</b> - 查看子账号的渲染任务数据</li>
    <li><b>权限分配</b> - 精细化控制子账号的功能权限</li>
</ul>

<p style="margin-top: 30px; color: #888;">
    此功能正在开发中，敬请期待...
</p>
    """, "👥", parent))
    router.register(VERIFICATION_ROUTE, lambda parent=None, **kwargs: InfoScreen("实名认证", """
<h3 style="color: #00d4aa;">🆔 实名认证</h3>

<p style="margin-top: 20px;"><b>认证类型：</b></p>

<h4 style="color: #e0e0e0; margin-top: 20px;">个人认证</h4>
<ul style="line-height: 2; color: #888;">
    <li>需要提供身份证正反面照片</li>
    <li>填写真实姓名和身份证号</li>
    <li>审核时间：1-3个工作日</li>
</ul>

<h4 style="color: #e0e0e0; margin-top: 20px;">企业认证</h4>
<ul style="line-height: 2; color: #888;">
    <li>需要提供营业执照照片</li>
    <li>填写企业名称和统一社会信用代码</li>
    <li>审核时间：3-5个工作日</li>
</ul>

<p style="margin-top: 30px; color: #888;">
    此功能正在开发中，敬请期待...
</p>
    """, "🆔", parent))
    router.register(SECURITY_ROUTE, lambda parent=None, **kwargs: InfoScreen("安全设置", """
<h3 style="color: #00d4aa;">🔒 安全设置</h3>

<p style="margin-top: 20px;"><b>功能包括：</b></p>
<ul style="line-height: 2.5;">
    <li><b>登录日志查看</b> - 查看最近的登录记录和IP地址</li>
    <li><b>账号安全提醒</b> - 异常登录和操作的实时提醒</li>
    <li><b>设备管理</b> - 管理已登录的设备，支持远程下线</li>
    <li><b>修改密码</b> - 定期修改密码提升安全性</li>
    <li><b>双因素认证</b> - 启用手机验证码或身份验证器</li>
</ul>

<p style="margin-top: 30px; color: #888;">
    此功能正在开发中，敬请期待...
</p>
    """, "🔒", parent))

    # Register info routes
    router.register(FIRST_CHARGE_ROUTE, FirstChargeScreen)
    router.register(CUSTOMER_SERVICE_ROUTE, CustomerServiceScreen)
    router.register(NOTIFICATION_ROUTE, NotificationScreen)

    # Placeholder routes
    router.register(ACCOUNT_ROUTE, RenderJobsScreen)
    router.register(SETTINGS_ROUTE, RenderJobsScreen)
