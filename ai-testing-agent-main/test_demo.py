import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://172.16.110.241:9060/yc-login/index?action=index&source=loginPage")
    page.get_by_role("textbox", name="用户名").click()
    page.get_by_role("textbox", name="用户名").fill("8005@ekf")
    page.get_by_role("textbox", name="密码").click()
    page.get_by_role("textbox", name="密码").fill("yq123456")
    page.get_by_role("button", name="登录").click()
    page.locator("a").filter(has_text="企业呼叫中心").click()
    page.get_by_title("侧边伸缩").click()
    page.get_by_role("link", name=" 通信管理").click()
    page.get_by_role("link", name="公告管理").click()
    page.get_by_role("link", name="发件箱").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("button", name="新增").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_text("选择组织架构").first.click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_text("选择组织架构").first.click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_text("测试部门").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_text("业务部门").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_text("业务部门").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("row", name="序号 工号 员工名称 员工账号").locator("span").nth(1).click()
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div").filter(has_text=re.compile(r"^主题审核$")).get_by_role("textbox").click()
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div").filter(has_text=re.compile(r"^主题审核$")).get_by_role("textbox").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("textbox", name="请选择").nth(2).click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("button", name="关闭").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("textbox", name="请选择").nth(2).click()
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div").filter(has_text=re.compile(r"^公告类型通用公告类型测试类型挪车类型银行类型$")).nth(1).click()
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div").filter(has_text=re.compile(r"^主题审核$")).get_by_role("textbox").dblclick()
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div").filter(has_text=re.compile(r"^主题审核$")).get_by_role("textbox").fill("自动化公告")
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div").filter(has_text=re.compile(r"^发布时间 失效时间$")).get_by_role("textbox").first.click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("textbox", name="请选择").nth(2).dblclick()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("button", name="关闭").click()
    page.locator("#cc-tx-notice-fjx").content_frame.locator("div:nth-child(21) > .el-picker-panel__body-wrapper > .el-picker-panel__body > .el-picker-panel__content > .el-date-table > tbody > tr:nth-child(6) > td:nth-child(5) > div > span").click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("textbox", name="请选择").nth(3).click()
    page.locator("#cc-tx-notice-fjx").content_frame.get_by_role("button", name="发送", exact=True).click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
