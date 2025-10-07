# Quickstart Guide: Cloud Rendering Desktop Client

**Feature**: 001-pyqt-uv-pyqt
**Date**: 2025-10-04

This quickstart validates the primary user scenarios from the feature specification.

## Prerequisites

- Python 3.10+ installed
- uv package manager installed (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
- Test API server running (or mock server for development)

## Setup

```bash
# Clone repository
cd /Users/luzhipeng/projects/modal_maya/maya_pyqt

# Create virtual environment with uv
uv venv

# Install dependencies
uv pip install -e ".[dev]"

# Compile Qt resources
pyside6-rcc resources/resources.qrc -o src/resources_rc.py

# Initialize local database
uv run python -m src.services.storage_service init

# Run tests
uv run pytest tests/
```

## User Scenario 1: Login Flow

**Goal**: User launches app and logs in with phone verification code

**Steps**:
1. Launch application:
   ```bash
   uv run python src/main.py
   ```

2. On login screen, enter phone number: `13812345678`

3. Click "获取验证码" (Get Verification Code) button
   - **Expected**: Button disabled for 60 seconds with countdown
   - **Expected**: SMS sent notification appears

4. Enter verification code: `123456`

5. (Optional) Check "30天自动登录" (30-day auto-login)

6. Click "登录" (Login) button
   - **Expected**: Navigate to main window with sidebar
   - **Expected**: Header shows user avatar and nickname
   - **Expected**: Default view is "渲染作业" (Render Jobs)

**Verification**:
- [ ] Login screen appears on first launch
- [ ] Phone input validates format (1[3-9]\d{9})
- [ ] Verification code button has cooldown
- [ ] Invalid code shows error message
- [ ] Successful login saves token locally
- [ ] Auto-login checkbox persists for 30 days

---

## User Scenario 2: View Render Jobs

**Goal**: User views their rendering jobs with status and progress

**Prerequisites**: User is logged in

**Steps**:
1. Click "渲染作业" (Render Jobs) in sidebar if not already there

2. Observe job list table with columns:
   - 场景名 (Scene Name)
   - 作业ID (Job ID)
   - 状态 (Status)
   - 完成进度 (Progress)
   - 渲染中 (Rendering)
   - 帧范围 (Frame Range)

3. Filter by status using dropdown:
   - Select "渲染中" (Rendering)
   - **Expected**: Only rendering jobs shown

4. Search for job:
   - Enter "maya" in search bar
   - **Expected**: Results filtered by scene name or ID

5. Sort by column:
   - Click "完成进度" (Progress) header
   - **Expected**: Jobs sorted by progress percentage

6. Click on a job row:
   - **Expected**: Job detail dialog opens
   - **Expected**: Shows first frame preview, progress, cost, logs

**Verification**:
- [ ] Table displays all user jobs
- [ ] Status badges colored correctly (green/blue/red/orange/gray)
- [ ] Progress bars show percentage accurately
- [ ] Real-time updates (jobs update every 2-5 seconds)
- [ ] Pagination works for 50+ jobs
- [ ] Time range filter (最近一个月) works
- [ ] Right-click shows context menu (pause/cancel/view details)

---

## User Scenario 3: Submit New Render Job

**Goal**: User submits a Maya scene for cloud rendering

**Prerequisites**: User is logged in, has Maya scene file

**Steps**:
1. Click "新建任务" or navigate to job submission (from mind map: part of AI云渲染)

2. Select scene file:
   - Click "选择场景文件" button
   - Choose `test_scene.ma` file
   - **Expected**: File path displayed
   - **Expected**: Environment auto-detection begins

3. Review detected environment:
   - **Expected**: Shows "Maya 2024" detected
   - **Expected**: Shows "Arnold 7.2.4" detected
   - **Expected**: Lists required assets

4. Check for missing assets:
   - **Expected**: If textures missing, warning dialog appears
   - **Expected**: Lists missing file paths
   - Fix: Add missing files or proceed anyway

5. Configure render settings:
   - Resolution: Select "1920x1080"
   - Frame range: Enter "1-120" with step "1"
   - Renderer: Confirm "Arnold 7.2.4"

6. Set budget limit (optional):
   - Enter "500.00" CNY
   - **Expected**: Job will auto-pause if cost exceeds limit

7. Click "提交" (Submit) button:
   - **Expected**: Upload progress bar appears
   - **Expected**: Job appears in job list with "上传中" status
   - **Expected**: First frame preview generates after upload

**Verification**:
- [ ] Scene file picker works
- [ ] Maya/plugins auto-detected correctly
- [ ] Asset scanning finds all dependencies
- [ ] Missing asset warning blocks submission
- [ ] Upload shows progress percentage
- [ ] Job appears in list immediately
- [ ] Can set upload priority by dragging in list

---

## User Scenario 4: Monitor Job Progress

**Goal**: User monitors an active rendering job in real-time

**Prerequisites**: User has a rendering job in progress

**Steps**:
1. Navigate to "渲染作业" (Render Jobs)

2. Find job with status "渲染中" (Rendering)

3. Observe real-time updates:
   - **Expected**: Progress bar increases
   - **Expected**: Frames completed counter updates (e.g., "45/120")
   - **Expected**: Time elapsed increases
   - **Expected**: Cost accumulates

4. Click job to view details:
   - **Expected**: Dialog shows larger first frame preview
   - **Expected**: Logs tab shows recent log entries
   - **Expected**: Can export logs to .txt file

5. Play rendered frames (if multiple completed):
   - Click play button in preview
   - **Expected**: Frames play sequentially
   - Adjust playback speed
   - **Expected**: Speed changes (0.5x, 1x, 2x)

6. Pause job:
   - Right-click → "暂停" (Pause)
   - **Expected**: Status changes to "已暂停"
   - **Expected**: Rendering stops, cost stops accumulating

7. Resume job:
   - Right-click → "继续" (Resume)
   - **Expected**: Status changes to "渲染中"
   - **Expected**: Rendering continues from where it paused

**Verification**:
- [ ] Progress updates every 2-5 seconds
- [ ] First frame preview loads after upload
- [ ] Logs stream in real-time
- [ ] Frame playback works smoothly
- [ ] Pause/resume operations succeed
- [ ] Cost estimation accurate
- [ ] Notifications appear for job events (completion, failure)

---

## User Scenario 5: Download Completed Renders

**Goal**: User downloads finished render outputs

**Prerequisites**: User has completed render jobs

**Steps**:
1. Navigate to "我的下载" (My Downloads) in sidebar

2. View download list with filters:
   - Filter by project name
   - Filter by date range: "最近一周"
   - **Expected**: Only recent downloads shown

3. Select a download:
   - Click on download row
   - **Expected**: Shows project name, size, file count

4. Download files:
   - Click "下载" (Download) button
   - **Expected**: Download progress bar appears
   - **Expected**: Files saved to configured download path

5. Verify auto-download (if enabled in settings):
   - Complete a new job
   - **Expected**: Download starts automatically
   - **Expected**: Notification shows download complete

6. Open downloaded files:
   - Right-click → "打开文件夹" (Open Folder)
   - **Expected**: File explorer opens to download location

**Verification**:
- [ ] Download list shows all completed jobs
- [ ] Filters work correctly (project, date, type)
- [ ] Download progress accurate
- [ ] Pause/resume download works
- [ ] Auto-download triggers on job completion
- [ ] Downloaded files are not corrupted

---

## User Scenario 6: Configure Software Settings

**Goal**: User adds custom software/plugin configuration

**Prerequisites**: User is logged in

**Steps**:
1. Navigate to "设置" (Settings) in sidebar

2. Click "软件插件配置" (Software Plugin Configuration)

3. View existing configurations:
   - **Expected**: Shows list of configs (Maya, 3ds Max, etc.)
   - **Expected**: Each config shows software name and plugin list

4. Add new configuration:
   - Click "+ 添加配置" (Add Config) button
   - Enter config name: "CustomMaya2024"
   - Select software: "Maya"
   - Select version: "2024"
   - Add plugins:
     - Plugin: "mtoa" Version: "5.5.4"
     - Plugin: "redshift" Version: "2025.6.0"
   - Click "保存" (Save)

5. Edit existing configuration:
   - Click on "YTKJ_Ice" config
   - Change plugin version: "mtoa 5.5.4" → "mtoa 5.6.0"
   - Click "保存" (Save)
   - **Expected**: Config updated successfully

6. Delete configuration:
   - Right-click on "wolf-test1" → "删除" (Delete)
   - Confirm deletion
   - **Expected**: Config removed from list

**Verification**:
- [ ] Configuration list loads
- [ ] Can add new configurations
- [ ] Plugin version selectors work
- [ ] Can edit existing configurations
- [ ] Delete requires confirmation
- [ ] Configs persist after app restart

---

## User Scenario 7: Manage Account

**Goal**: User views/edits profile and manages sub-accounts

**Prerequisites**: User is logged in

**Steps**:
1. Navigate to "我的账号" (My Account) in sidebar

2. View profile:
   - **Expected**: Shows avatar, nickname, phone, WeChat ID
   - **Expected**: Shows current balance

3. Edit profile:
   - Click "编辑" (Edit) button
   - Change nickname to "NewNickname"
   - Upload new avatar image
   - Click "保存" (Save)
   - **Expected**: Profile updated, avatar changes in header

4. View balance and recharge:
   - Click "充值" (Recharge) button
   - **Expected**: Opens online payment page (or external browser)

5. View transaction history:
   - Click "费用明细" (Transaction Details) tab
   - Select date range: Last month
   - **Expected**: Shows all charges and render costs
   - **Expected**: Each row shows type, amount, time, description

6. Create sub-account:
   - Click "子账号管理" (Sub-Account Management) tab
   - Click "+ 添加子账号" (Add Sub-Account)
   - Enter phone: "13987654321"
   - Enter nickname: "SubUser1"
   - Set permissions:
     - Cost quota: "1000.00" CNY
     - Task quota: "50" jobs
     - Can create sub-accounts: No
   - Click "创建" (Create)
   - **Expected**: Sub-account appears in list

7. Freeze sub-account:
   - Find "SubUser1" in list
   - Click "冻结" (Freeze) button
   - **Expected**: Status changes to "已冻结"
   - **Expected**: Sub-account cannot login

**Verification**:
- [ ] Profile data displays correctly
- [ ] Can update nickname and avatar
- [ ] Balance shows accurate amount
- [ ] Transaction history complete and sortable
- [ ] Sub-account creation works
- [ ] Permission limits enforced
- [ ] Freeze/unfreeze operations work

---

## User Scenario 8: Use Customer Service

**Goal**: User gets help via AI customer service

**Prerequisites**: User is logged in

**Steps**:
1. Click "在线客服" (Online Support) button in header

2. Chat widget opens:
   - **Expected**: AI greeting message appears
   - **Expected**: Quick action buttons shown

3. Ask question:
   - Type: "Why did my render job fail?"
   - Send message
   - **Expected**: AI responds with troubleshooting steps

4. Continue conversation:
   - Follow up: "I'm still getting errors"
   - **Expected**: AI provides more detailed help

5. Escalate to human:
   - If AI can't resolve (after 3+ exchanges)
   - **Expected**: "转人工客服" (Transfer to Human) button appears
   - Click button
   - **Expected**: "正在为您接入人工客服..." message
   - **Expected**: Human agent joins chat

**Verification**:
- [ ] Chat widget accessible from any screen
- [ ] AI responds within 2 seconds
- [ ] Multi-turn conversation works
- [ ] Escalation triggers after repeated unresolved queries
- [ ] Human transfer notification shown
- [ ] Chat history persists during session

---

## Integration Test: Complete Workflow

**Goal**: Test full workflow from login to download

**Steps**:
1. Launch app → Login with phone verification
2. Submit new Maya render job with 10 frames
3. Monitor job progress until completion
4. Download completed render
5. View transaction to verify cost
6. Logout and verify auto-login on next launch

**Expected Duration**: 5-10 minutes (depending on render time)

**Verification**:
- [ ] All steps complete without errors
- [ ] UI remains responsive throughout
- [ ] Data persists across app restarts
- [ ] No memory leaks or crashes
- [ ] All screenshots match UI exactly

---

## Performance Benchmarks

**UI Responsiveness**:
- Main window launch: < 2 seconds
- Screen navigation: < 100ms
- Table rendering (1000 jobs): < 500ms
- Real-time progress updates: 2-5 second intervals
- Search/filter operations: < 200ms

**Data Operations**:
- API calls: < 500ms for list endpoints
- File upload: Limited by network, shows accurate progress
- Database queries: < 50ms for local data

**Resource Usage**:
- Memory: < 200MB idle, < 500MB with active uploads
- CPU: < 5% idle, < 20% during uploads
- Disk: < 100MB for app + reasonable cache

---

## Troubleshooting

**Login fails**:
- Verify API server is running
- Check network connectivity
- Validate phone number format

**Jobs not appearing**:
- Check API authentication token
- Verify local database initialized
- Check sync status in logs

**UI not updating**:
- Verify QThread workers running
- Check signal/slot connections
- Review Qt event loop

**Styling issues**:
- Verify QSS files compiled into resources
- Check Qt resource system initialized
- Validate color palette matches screenshots

---

## Next Steps

After validating this quickstart:
1. Run full test suite: `uv run pytest tests/ -v`
2. Visual verification against all 11 screenshots
3. Cross-platform testing (Windows, macOS, Linux)
4. Performance profiling with realistic data
5. Accessibility testing (keyboard navigation, screen readers)

## Success Criteria

- [ ] All 8 user scenarios complete successfully
- [ ] Integration test passes end-to-end
- [ ] Performance benchmarks met
- [ ] UI matches screenshots pixel-perfectly
- [ ] No critical bugs or crashes
- [ ] All constitutional principles followed
