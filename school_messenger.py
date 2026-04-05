<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>School Messenger - Admin Edition</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0f1419; color: #fff; height: 100vh; overflow: hidden; }
        .app { display: flex; height: 100vh; }
        
        /* Sidebar */
        .sidebar { width: 360px; background: #17212b; border-right: 1px solid #242f3d; display: flex; flex-direction: column; }
        .sidebar-header { padding: 15px; background: #17212b; border-bottom: 1px solid #242f3d; display: flex; justify-content: space-between; align-items: center; }
        .menu-btn { width: 40px; height: 40px; border-radius: 50%; border: none; background: #242f3d; color: #fff; cursor: pointer; font-size: 18px; }
        .search-box { padding: 10px 15px; }
        .search-box input { width: 100%; padding: 10px 15px; border-radius: 20px; border: none; background: #242f3d; color: #fff; outline: none; }
        
        /* Tabs */
        .tabs { display: flex; border-bottom: 1px solid #242f3d; }
        .tab { flex: 1; padding: 15px; text-align: center; cursor: pointer; color: #6c7883; transition: 0.2s; font-size: 13px; }
        .tab.active { color: #fff; border-bottom: 2px solid #3390ec; }
        .tab:hover { color: #fff; }
        
        /* Lists */
        .list { flex: 1; overflow-y: auto; }
        .list-item { display: flex; align-items: center; padding: 12px 15px; cursor: pointer; transition: 0.2s; border-bottom: 1px solid #242f3d; }
        .list-item:hover { background: #2b5278; }
        .avatar { width: 50px; height: 50px; border-radius: 50%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; font-size: 20px; margin-right: 12px; }
        .item-info { flex: 1; }
        .item-name { font-weight: 500; margin-bottom: 4px; }
        .item-preview { color: #6c7883; font-size: 14px; }
        .item-meta { text-align: right; }
        .item-time { color: #6c7883; font-size: 12px; }
        .unread { background: #3390ec; color: #fff; padding: 2px 8px; border-radius: 10px; font-size: 12px; margin-top: 4px; display: inline-block; }
        
        /* Admin Badge */
        .admin-badge { background: #e74c3c; color: #fff; padding: 2px 8px; border-radius: 10px; font-size: 10px; margin-left: 8px; font-weight: 600; }
        .user-badge { background: #3ba55d; color: #fff; padding: 2px 8px; border-radius: 10px; font-size: 10px; margin-left: 8px; font-weight: 600; }
        
        /* Chat Area */
        .chat-area { flex: 1; display: flex; flex-direction: column; background: #0e1621; }
        .chat-header { padding: 15px; background: #17212b; border-bottom: 1px solid #242f3d; display: flex; align-items: center; }
        .chat-header .avatar { width: 40px; height: 40px; }
        .chat-header-info { flex: 1; margin-left: 12px; }
        .chat-header-name { font-weight: 500; }
        .chat-header-status { color: #3ba55d; font-size: 14px; }
        .header-actions { display: flex; gap: 15px; }
        .header-btn { width: 40px; height: 40px; border-radius: 50%; border: none; background: transparent; color: #6c7883; cursor: pointer; font-size: 20px; transition: 0.2s; }
        .header-btn:hover { background: #242f3d; color: #fff; }
        
        .messages { flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 10px; }
        .message { max-width: 70%; padding: 10px 15px; border-radius: 12px; position: relative; word-wrap: break-word; }
        .message.incoming { align-self: flex-start; background: #182533; }
        .message.outgoing { align-self: flex-end; background: #2b5278; }
        .message-time { font-size: 11px; color: #6c7883; margin-top: 4px; text-align: right; }
        .message-sender { font-size: 12px; color: #3390ec; margin-bottom: 4px; }
        
        /* Voice message */
        .voice-message { display: flex; align-items: center; gap: 10px; padding: 8px; background: rgba(0,0,0,0.2); border-radius: 20px; }
        .voice-play { width: 36px; height: 36px; border-radius: 50%; border: none; background: #3390ec; color: #fff; cursor: pointer; display: flex; align-items: center; justify-content: center; }
        .voice-wave { display: flex; align-items: center; gap: 2px; height: 30px; }
        .voice-bar { width: 3px; background: #3390ec; border-radius: 2px; animation: wave 1s ease-in-out infinite; }
        @keyframes wave { 0%, 100% { height: 10px; } 50% { height: 25px; } }
        .voice-duration { font-size: 12px; color: #6c7883; }
        
        .input-area { padding: 15px; background: #17212b; display: flex; align-items: center; gap: 10px; }
        .attach-btn { width: 44px; height: 44px; border-radius: 50%; border: none; background: transparent; color: #6c7883; cursor: pointer; font-size: 24px; }
        .message-input { flex: 1; padding: 12px 20px; border-radius: 22px; border: none; background: #242f3d; color: #fff; outline: none; }
        .send-btn, .voice-btn { width: 44px; height: 44px; border-radius: 50%; border: none; background: #3390ec; color: #fff; cursor: pointer; font-size: 20px; transition: 0.2s; }
        .send-btn:hover, .voice-btn:hover { background: #2a7bc8; }
        .voice-btn.recording { background: #e74c3c; animation: pulse 1.5s infinite; }
        @keyframes pulse { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.1); } }
        
        /* Call Overlay */
        .call-overlay { position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,0.95); z-index: 1000; display: none; flex-direction: column; align-items: center; justify-content: center; }
        .call-overlay.active { display: flex; }
        .call-avatar { width: 150px; height: 150px; border-radius: 50%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; font-size: 60px; margin-bottom: 30px; }
        .call-name { font-size: 28px; margin-bottom: 10px; }
        .call-status { color: #6c7883; font-size: 18px; margin-bottom: 40px; }
        .call-timer { font-size: 24px; color: #3ba55d; margin-bottom: 40px; }
        .call-actions { display: flex; gap: 30px; }
        .call-btn { width: 70px; height: 70px; border-radius: 50%; border: none; cursor: pointer; font-size: 28px; transition: 0.2s; }
        .call-btn.mute { background: #242f3d; color: #fff; }
        .call-btn.end { background: #e74c3c; color: #fff; }
        .call-btn:hover { transform: scale(1.1); }
        
        /* Auth Screen */
        .auth-screen { position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: #17212b; z-index: 2000; display: flex; align-items: center; justify-content: center; }
        .auth-box { background: #242f3d; padding: 40px; border-radius: 20px; width: 450px; text-align: center; }
        .auth-box h2 { margin-bottom: 10px; color: #fff; }
        .auth-subtitle { color: #6c7883; margin-bottom: 30px; font-size: 14px; }
        .auth-input { width: 100%; padding: 15px; margin-bottom: 15px; border-radius: 10px; border: none; background: #17212b; color: #fff; outline: none; }
        .auth-btn { width: 100%; padding: 15px; border-radius: 10px; border: none; background: #3390ec; color: #fff; font-size: 16px; cursor: pointer; margin-bottom: 15px; }
        .auth-btn:hover { background: #2a7bc8; }
        .auth-btn.admin-btn { background: #e74c3c; }
        .auth-btn.admin-btn:hover { background: #c0392b; }
        .auth-switch { color: #6c7883; cursor: pointer; margin-top: 10px; }
        .auth-switch:hover { color: #3390ec; }
        .role-selector { display: flex; gap: 10px; margin-bottom: 20px; }
        .role-btn { flex: 1; padding: 12px; border: 2px solid #242f3d; background: transparent; color: #6c7883; border-radius: 10px; cursor: pointer; transition: 0.2s; }
        .role-btn.active { border-color: #3390ec; color: #fff; background: rgba(51, 144, 236, 0.1); }
        .role-btn.admin.active { border-color: #e74c3c; color: #fff; background: rgba(231, 76, 60, 0.1); }
        
        /* Empty State */
        .empty-state { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #6c7883; }
        .empty-state h3 { margin-bottom: 10px; color: #fff; }
        
        /* Call Log */
        .call-icon { width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 12px; }
        .call-icon.incoming { background: #3ba55d; color: #fff; }
        .call-icon.outgoing { background: #3390ec; color: #fff; }
        .call-icon.missed { background: #e74c3c; color: #fff; }
        .call-type { font-size: 12px; color: #6c7883; }
        
        /* JOURNAL STYLES */
        .journal-container { flex: 1; overflow-y: auto; padding: 20px; }
        
        .journal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 25px;
            padding-bottom: 15px;
            border-bottom: 2px solid #242f3d;
        }
        
        .journal-title {
            font-size: 24px;
            font-weight: 600;
            color: #fff;
        }
        
        .journal-filters {
            display: flex;
            gap: 10px;
        }
        
        .filter-btn {
            padding: 8px 16px;
            border-radius: 20px;
            border: 1px solid #242f3d;
            background: #17212b;
            color: #6c7883;
            cursor: pointer;
            transition: 0.2s;
        }
        
        .filter-btn.active, .filter-btn:hover {
            background: #3390ec;
            color: #fff;
            border-color: #3390ec;
        }
        
        .filter-btn.admin {
            background: #e74c3c;
            border-color: #e74c3c;
        }
        
        .filter-btn.admin:hover {
            background: #c0392b;
        }
        
        /* Stats Cards */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
            margin-bottom: 25px;
        }
        
        .stat-card {
            background: #17212b;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            border: 1px solid #242f3d;
        }
        
        .stat-value {
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 5px;
        }
        
        .stat-value.good { color: #3ba55d; }
        .stat-value.warning { color: #f1c40f; }
        .stat-value.danger { color: #e74c3c; }
        .stat-value.info { color: #3390ec; }
        
        .stat-label {
            color: #6c7883;
            font-size: 13px;
        }
        
        /* Sections */
        .journal-section {
            background: #17212b;
            border-radius: 12px;
            margin-bottom: 20px;
            overflow: hidden;
            border: 1px solid #242f3d;
        }
        
        .section-header {
            padding: 15px 20px;
            background: #1e2a38;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .section-title {
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .section-icon {
            font-size: 20px;
        }
        
        .section-content {
            padding: 20px;
        }
        
        /* Grades Table */
        .grades-table {
            width: 100%;
            border-collapse: collapse;
        }
        
        .grades-table th,
        .grades-table td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #242f3d;
        }
        
        .grades-table th {
            color: #6c7883;
            font-weight: 500;
            font-size: 13px;
        }
        
        .grade-badge {
            display: inline-block;
            width: 36px;
            height: 36px;
            line-height: 36px;
            text-align: center;
            border-radius: 50%;
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            transition: 0.2s;
        }
        
        .grade-badge:hover {
            transform: scale(1.1);
        }
        
        .grade-5 { background: #3ba55d; }
        .grade-4 { background: #3390ec; }
        .grade-3 { background: #f1c40f; color: #000; }
        .grade-2 { background: #e74c3c; }
        
        .subject-name {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .subject-icon {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
        }
        
        /* Attendance */
        .attendance-calendar {
            display: grid;
            grid-template-columns: repeat(7, 1fr);
            gap: 8px;
            margin-bottom: 20px;
        }
        
        .calendar-day {
            aspect-ratio: 1;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            background: #242f3d;
            cursor: pointer;
            transition: 0.2s;
            font-size: 12px;
            position: relative;
        }
        
        .calendar-day:hover {
            background: #3390ec;
        }
        
        .calendar-day.present { background: #3ba55d; }
        .calendar-day.absent { background: #e74c3c; }
        .calendar-day.late { background: #f1c40f; color: #000; }
        
        .day-number {
            font-weight: 600;
            font-size: 16px;
        }
        
        .attendance-legend {
            display: flex;
            gap: 20px;
            justify-content: center;
        }
        
        .legend-item {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 13px;
            color: #6c7883;
        }
        
        .legend-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
        }
        
        /* Admin Edit Controls */
        .edit-controls {
            display: flex;
            gap: 10px;
            margin-bottom: 15px;
            padding: 15px;
            background: rgba(231, 76, 60, 0.1);
            border-radius: 10px;
            border: 1px solid rgba(231, 76, 60, 0.3);
        }
        
        .edit-btn {
            padding: 8px 16px;
            border-radius: 8px;
            border: none;
            cursor: pointer;
            font-size: 13px;
            transition: 0.2s;
        }
        
        .edit-btn.save {
            background: #3ba55d;
            color: #fff;
        }
        
        .edit-btn.cancel {
            background: #6c7883;
            color: #fff;
        }
        
        .edit-btn.add {
            background: #3390ec;
            color: #fff;
        }
        
        .edit-select {
            padding: 8px 12px;
            border-radius: 8px;
            border: 1px solid #e74c3c;
            background: #17212b;
            color: #fff;
            outline: none;
        }
        
        /* Student Selector */
        .student-selector {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            overflow-x: auto;
            padding-bottom: 10px;
        }
        
        .student-chip {
            padding: 10px 20px;
            background: #242f3d;
            border-radius: 20px;
            cursor: pointer;
            white-space: nowrap;
            transition: 0.2s;
            border: 2px solid transparent;
        }
        
        .student-chip:hover {
            background: #3390ec;
        }
        
        .student-chip.active {
            background: #3390ec;
            border-color: #fff;
        }
        
        /* Homework */
        .homework-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        
        .homework-item {
            background: #242f3d;
            border-radius: 10px;
            padding: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: 0.2s;
        }
        
        .homework-item:hover {
            background: #2b5278;
        }
        
        .homework-info {
            flex: 1;
        }
        
        .homework-subject {
            font-weight: 600;
            margin-bottom: 5px;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .homework-text {
            color: #6c7883;
            font-size: 14px;
            margin-bottom: 8px;
        }
        
        .homework-meta {
            display: flex;
            gap: 15px;
            font-size: 12px;
            color: #8b9bb4;
        }
        
        .homework-status {
            padding: 6px 12px;
            border-radius: 15px;
            font-size: 12px;
            font-weight: 500;
        }
        
        .status-pending { background: #f1c40f; color: #000; }
        .status-submitted { background: #3ba55d; }
        .status-checked { background: #3390ec; }
        .status-overdue { background: #e74c3c; }
        
        .homework-actions {
            display: flex;
            gap: 10px;
        }
        
        .hw-btn {
            padding: 8px 16px;
            border-radius: 8px;
            border: none;
            cursor: pointer;
            font-size: 13px;
            transition: 0.2s;
        }
        
        .hw-btn-primary {
            background: #3390ec;
            color: #fff;
        }
        
        .hw-btn-secondary {
            background: #242f3d;
            color: #fff;
            border: 1px solid #3390ec;
        }
        
        .hw-btn:hover {
            opacity: 0.8;
        }
        
        /* Add Homework Form */
        .add-hw-form {
            background: #1e2a38;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            display: none;
        }
        
        .add-hw-form.active {
            display: block;
        }
        
        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-bottom: 15px;
        }
        
        .form-input, .form-select, .form-textarea {
            width: 100%;
            padding: 12px;
            border-radius: 8px;
            border: 1px solid #242f3d;
            background: #17212b;
            color: #fff;
            outline: none;
        }
        
        .form-textarea {
            min-height: 80px;
            resize: vertical;
            margin-bottom: 15px;
        }
        
        .form-actions {
            display: flex;
            gap: 10px;
            justify-content: flex-end;
        }
        
        /* Progress Bar */
        .progress-container {
            margin-top: 10px;
        }
        
        .progress-bar {
            height: 8px;
            background: #242f3d;
            border-radius: 4px;
            overflow: hidden;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #3390ec, #3ba55d);
            border-radius: 4px;
            transition: width 0.5s;
        }
        
        .progress-text {
            font-size: 12px;
            color: #6c7883;
            margin-top: 5px;
            text-align: right;
        }
        
        /* File Upload */
        .file-upload-zone {
            border: 2px dashed #3390ec;
            border-radius: 10px;
            padding: 30px;
            text-align: center;
            cursor: pointer;
            transition: 0.2s;
            margin-bottom: 15px;
        }
        
        .file-upload-zone:hover {
            background: rgba(51, 144, 236, 0.1);
        }
        
        .upload-icon {
            font-size: 40px;
            margin-bottom: 10px;
        }
        
        /* Modal */
        .modal {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.8);
            z-index: 3000;
            display: none;
            align-items: center;
            justify-content: center;
        }
        
        .modal.active {
            display: flex;
        }
        
        .modal-content {
            background: #242f3d;
            padding: 30px;
            border-radius: 15px;
            width: 400px;
            text-align: center;
        }
        
        .modal-title {
            font-size: 20px;
            margin-bottom: 20px;
        }
        
        .grade-options {
            display: flex;
            gap: 15px;
            justify-content: center;
            margin-bottom: 20px;
        }
        
        .grade-option {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            border: 3px solid transparent;
            cursor: pointer;
            font-size: 24px;
            font-weight: bold;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: 0.2s;
        }
        
        .grade-option:hover {
            transform: scale(1.1);
        }
        
        .grade-option.selected {
            border-color: #fff;
            box-shadow: 0 0 20px rgba(255,255,255,0.3);
        }
        
        .hidden { display: none !important; }
        
        /* Animations */
        @keyframes slideIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .animate-in {
            animation: slideIn 0.3s ease-out;
        }
        
        /* Admin Panel Indicator */
        .admin-panel-indicator {
            position: fixed;
            top: 20px;
            right: 20px;
            background: #e74c3c;
            color: #fff;
            padding: 10px 20px;
            border-radius: 20px;
            font-weight: 600;
            z-index: 100;
            display: none;
        }
        
        .admin-panel-indicator.active {
            display: block;
        }
    </style>
</head>
<body>
    <!-- Admin Panel Indicator -->
    <div class="admin-panel-indicator" id="adminIndicator">
        🔴 РЕЖИМ АДМИНИСТРАТОРА
    </div>

    <!-- Grade Edit Modal -->
    <div class="modal" id="gradeModal">
        <div class="modal-content">
            <div class="modal-title">Выставить оценку</div>
            <div class="grade-options">
                <div class="grade-option grade-5" data-grade="5" onclick="selectGrade(5)">5</div>
                <div class="grade-option grade-4" data-grade="4" onclick="selectGrade(4)">4</div>
                <div class="grade-option grade-3" data-grade="3" onclick="selectGrade(3)">3</div>
                <div class="grade-option grade-2" data-grade="2" onclick="selectGrade(2)">2</div>
            </div>
            <div class="form-actions">
                <button class="edit-btn cancel" onclick="closeGradeModal()">Отмена</button>
                <button class="edit-btn save" onclick="saveGrade()">Сохранить</button>
            </div>
        </div>
    </div>

    <!-- Auth Screen -->
    <div class="auth-screen" id="authScreen">
        <div class="auth-box">
            <h2 id="authTitle">School Messenger</h2>
            <div class="auth-subtitle">Электронный журнал и мессенджер</div>
            
            <div class="role-selector">
                <button class="role-btn active" onclick="selectRole('user')">👨‍🎓 Ученик</button>
                <button class="role-btn admin" onclick="selectRole('admin')">👨‍🏫 Администратор</button>
            </div>
            
            <input type="email" class="auth-input" id="emailInput" placeholder="Email">
            <input type="password" class="auth-input" id="passwordInput" placeholder="Пароль">
            
            <button class="auth-btn" id="authBtn" onclick="login()">Войти</button>
            <div class="auth-switch" id="authSwitch">Нет аккаунта? Зарегистрироваться</div>
            
            <div style="margin-top: 20px; padding-top: 20px; border-top: 1px solid #242f3d; font-size: 12px; color: #6c7883;">
                <div><strong>Админ доступ:</strong> admin@school.ru / admin123</div>
                <div style="margin-top: 5px;"><strong>Ученик:</strong> любой email / пароль</div>
            </div>
        </div>
    </div>

    <!-- Call Overlay -->
    <div class="call-overlay" id="callOverlay">
        <div class="call-avatar" id="callAvatar">👤</div>
        <div class="call-name" id="callName">Имя</div>
        <div class="call-status" id="callStatus">Звонок...</div>
        <div class="call-timer hidden" id="callTimer">00:00</div>
        <div class="call-actions">
            <button class="call-btn mute" id="muteBtn">🎤</button>
            <button class="call-btn end" id="endCallBtn">📞</button>
        </div>
    </div>

    <!-- Main App -->
    <div class="app" id="mainApp" style="display: none;">
        <!-- Sidebar -->
        <div class="sidebar">
            <div class="sidebar-header">
                <button class="menu-btn" id="menuBtn">☰</button>
                <span id="userEmail"></span>
                <span id="userRoleBadge"></span>
            </div>
            <div class="search-box">
                <input type="text" placeholder="Поиск" id="searchInput">
            </div>
            <div class="tabs">
                <div class="tab active" data-tab="chats">Чаты</div>
                <div class="tab" data-tab="calls">Звонки</div>
                <div class="tab" data-tab="journal">📚 Журнал</div>
            </div>
            <div class="list" id="chatsList"></div>
            <div class="list hidden" id="callsList"></div>
            <div class="list hidden" id="journalList"></div>
        </div>

        <!-- Chat Area -->
        <div class="chat-area" id="chatArea">
            <div class="empty-state" id="emptyState">
                <h3>Выберите чат</h3>
                <p>Начните общение</p>
            </div>
            
            <div class="chat-header hidden" id="chatHeader">
                <div class="avatar" id="chatAvatar">👤</div>
                <div class="chat-header-info">
                    <div class="chat-header-name" id="chatName">Имя</div>
                    <div class="chat-header-status">в сети</div>
                </div>
                <div class="header-actions">
                    <button class="header-btn" id="audioCallBtn">📞</button>
                    <button class="header-btn" id="videoCallBtn">📹</button>
                    <button class="header-btn">⋮</button>
                </div>
            </div>
            
            <div class="messages hidden" id="messages"></div>
            
            <div class="input-area hidden" id="inputArea">
                <button class="attach-btn">📎</button>
                <input type="text" class="message-input" id="messageInput" placeholder="Сообщение">
                <button class="voice-btn" id="voiceBtn">🎤</button>
                <button class="send-btn hidden" id="sendBtn">➤</button>
            </div>
        </div>

        <!-- Journal Area -->
        <div class="chat-area hidden" id="journalArea">
            <div class="journal-container">
                <div class="journal-header">
                    <div class="journal-title">📚 Электронный журнал</div>
                    <div class="journal-filters">
                        <button class="filter-btn active" onclick="showJournalSection('all')">Всё</button>
                        <button class="filter-btn" onclick="showJournalSection('grades')">Оценки</button>
                        <button class="filter-btn" onclick="showJournalSection('attendance')">Посещаемость</button>
                        <button class="filter-btn" onclick="showJournalSection('homework')">ДЗ</button>
                    </div>
                </div>

                <!-- Student Selector (Admin Only) -->
                <div class="student-selector hidden" id="studentSelector">
                    <div class="student-chip active" onclick="selectStudent(0)">Иванов И.</div>
                    <div class="student-chip" onclick="selectStudent(1)">Петрова М.</div>
                    <div class="student-chip" onclick="selectStudent(2)">Сидоров А.</div>
                    <div class="student-chip" onclick="selectStudent(3)">Козлова Е.</div>
                    <div class="student-chip" onclick="selectStudent(4)">Морозов Д.</div>
                </div>

                <!-- Admin Edit Controls -->
                <div class="edit-controls hidden" id="adminControls">
                    <span style="color: #e74c3c; font-weight: 600;">🔴 Режим редактирования:</span>
                    <button class="edit-btn save" onclick="saveAllChanges()">💾 Сохранить все</button>
                    <button class="edit-btn cancel" onclick="cancelEdit()">❌ Отмена</button>
                </div>

                <!-- Stats -->
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-value good" id="avgGrade">4.5</div>
                        <div class="stat-label">Средний балл</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value info" id="attendanceRate">92%</div>
                        <div class="stat-label">Посещаемость</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value warning" id="pendingHw">3</div>
                        <div class="stat-label">ДЗ на проверке</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value good" id="completedHw">24</div>
                        <div class="stat-label">Выполнено ДЗ</div>
                    </div>
                </div>

                <!-- Grades Section -->
                <div class="journal-section" id="gradesSection">
                    <div class="section-header">
                        <div class="section-title">
                            <span class="section-icon">📝</span>
                            Оценки <span id="currentStudentName" style="color: #6c7883; font-size: 14px; margin-left: 10px;"></span>
                        </div>
                        <button class="filter-btn" onclick="toggleGradeFilter()">Все предметы ▼</button>
                    </div>
                    <div class="section-content">
                        <table class="grades-table">
                            <thead>
                                <tr>
                                    <th>Предмет</th>
                                    <th>Текущая</th>
                                    <th>Последние оценки</th>
                                    <th>Средний</th>
                                    <th>Тренд</th>
                                </tr>
                            </thead>
                            <tbody id="gradesTableBody">
                                <!-- Generated by JS -->
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- Attendance Section -->
                <div class="journal-section" id="attendanceSection">
                    <div class="section-header">
                        <div class="section-title">
                            <span class="section-icon">📅</span>
                            Посещаемость — Апрель 2026
                        </div>
                        <div class="journal-filters">
                            <button class="filter-btn active">Месяц</button>
                            <button class="filter-btn">Семестр</button>
                            <button class="filter-btn">Год</button>
                        </div>
                    </div>
                    <div class="section-content">
                        <div class="attendance-calendar" id="attendanceCalendar">
                            <!-- Generated by JS -->
                        </div>
                        <div class="attendance-legend">
                            <div class="legend-item">
                                <div class="legend-dot" style="background: #3ba55d;"></div>
                                <span>Был (18)</span>
                            </div>
                            <div class="legend-item">
                                <div class="legend-dot" style="background: #e74c3c;"></div>
                                <span>Пропуск (2)</span>
                            </div>
                            <div class="legend-item">
                                <div class="legend-dot" style="background: #f1c40f;"></div>
                                <span>Опоздание (1)</span>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Homework Section -->
                <div class="journal-section" id="homeworkSection">
                    <div class="section-header">
                        <div class="section-title">
                            <span class="section-icon">📖</span>
                            Домашние задания
                        </div>
                        <button class="filter-btn" onclick="toggleAddHomework()">+ Добавить ДЗ</button>
                    </div>
                    <div class="section-content">
                        <!-- Add Homework Form -->
                        <div class="add-hw-form" id="addHwForm">
                            <div class="form-row">
                                <select class="form-select" id="hwSubject">
                                    <option>Математика</option>
                                    <option>Русский язык</option>
                                    <option>Физика</option>
                                    <option>История</option>
                                    <option>Английский</option>
                                </select>
                                <input type="date" class="form-input" id="hwDate">
                            </div>
                            <textarea class="form-textarea" id="hwText" placeholder="Описание задания..."></textarea>
                            <div class="file-upload-zone" onclick="document.getElementById('hwFile').click()">
                                <div class="upload-icon">📁</div>
                                <div>Перетащите файлы или нажмите для загрузки</div>
                                <input type="file" id="hwFile" style="display: none;" multiple>
                            </div>
                            <div class="form-actions">
                                <button class="edit-btn cancel" onclick="toggleAddHomework()">Отмена</button>
                                <button class="edit-btn save" onclick="addHomework()">Отправить на проверку</button>
                            </div>
                        </div>

                        <div class="homework-list" id="homeworkList">
                            <!-- Generated by JS -->
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // ==================== AUTHENTICATION SYSTEM ====================
        
        // Admin credentials (hardcoded for demo)
        const ADMIN_CREDENTIALS = {
            email: 'admin@school.ru',
            password: 'admin123'
        };
        
        // User database (simulated)
        const users = [
            { id: 1, name: 'Александр', email: 'alex@mail.com', avatar: '👨‍💼', role: 'user' },
            { id: 2, name: 'Мария', email: 'maria@mail.com', avatar: '👩‍💼', role: 'user' },
            { id: 3, name: 'Дмитрий', email: 'dima@mail.com', avatar: '👨‍🔬', role: 'user' },
            { id: 4, name: 'Елена', email: 'elena@mail.com', avatar: '👩‍🎨', role: 'user' },
            { id: 5, name: 'Иван', email: 'ivan@mail.com', avatar: '👨‍🚀', role: 'user' }
        ];
        
        const students = [
            { id: 1, name: 'Иванов Иван', grades: {}, attendance: [] },
            { id: 2, name: 'Петрова Мария', grades: {}, attendance: [] },
            { id: 3, name: 'Сидоров Алексей', grades: {}, attendance: [] },
            { id: 4, name: 'Козлова Елена', grades: {}, attendance: [] },
            { id: 5, name: 'Морозов Дмитрий', grades: {}, attendance: [] }
        ];
        
        let currentUser = null;
        let isAdmin = false;
        let selectedRole = 'user';
        let currentStudentIndex = 0;
        let editingGrade = null;
        
        // State
        let currentChat = null;
        let ws = null;
        let mediaRecorder = null;
        let audioChunks = [];
        let isRecording = false;
        let callTimer = null;
        let callSeconds = 0;
        let messages = {};
        let calls = [];
        
        // Journal Data
        let subjects = [
            { name: 'Математика', icon: '📐', color: '#e74c3c', grades: [5, 4, 5, 5, 4], current: 5 },
            { name: 'Русский язык', icon: '📖', color: '#3498db', grades: [4, 4, 5, 4, 4], current: 4 },
            { name: 'Физика', icon: '⚛️', color: '#9b59b6', grades: [5, 5, 4, 5, 5], current: 5 },
            { name: 'История', icon: '🏛️', color: '#f39c12', grades: [4, 3, 4, 4, 5], current: 4 },
            { name: 'Английский', icon: '🇬🇧', color: '#1abc9c', grades: [5, 5, 5, 4, 5], current: 5 },
            { name: 'Биология', icon: '🧬', color: '#2ecc71', grades: [4, 4, 4, 5, 4], current: 4 }
        ];
        
        let homework = [
            { id: 1, subject: 'Математика', text: '№ 145-148, стр. 67. Решить квадратные уравнения.', date: '2026-04-05', status: 'pending', submitted: null },
            { id: 2, subject: 'Физика', text: 'Параграф 12, ответить на вопросы. Задача № 45.', date: '2026-04-06', status: 'submitted', submitted: '2026-04-04' },
            { id: 3, subject: 'Русский язык', text: 'Сочинение на тему "Весна" (2 стр.)', date: '2026-04-07', status: 'checked', submitted: '2026-04-03', grade: 5 },
            { id: 4, subject: 'История', text: 'Выучить даты: 1812, 1941, 1945', date: '2026-04-03', status: 'overdue', submitted: null },
            { id: 5, subject: 'Английский', text: 'Unit 5, exercises 1-5. Learn vocabulary.', date: '2026-04-08', status: 'pending', submitted: null }
        ];
        
        let attendanceData = [
            { day: 1, status: 'present' }, { day: 2, status: 'present' }, { day: 3, status: 'present' },
            { day: 4, status: 'absent' }, { day: 5, status: 'present' }, { day: 6, status: 'weekend' },
            { day: 7, status: 'weekend' }, { day: 8, status: 'present' }, { day: 9, status: 'present' },
            { day: 10, status: 'late' }, { day: 11, status: 'present' }, { day: 12, status: 'present' },
            { day: 13, status: 'weekend' }, { day: 14, status: 'weekend' }, { day: 15, status: 'present' },
            { day: 16, status: 'present' }, { day: 17, status: 'present' }, { day: 18, status: 'absent' },
            { day: 19, status: 'present' }, { day: 20, status: 'weekend' }, { day: 21, status: 'weekend' },
            { day: 22, status: 'present' }, { day: 23, status: 'present' }, { day: 24, status: 'present' },
            { day: 25, status: 'present' }, { day: 26, status: 'present' }, { day: 27, status: 'weekend' },
            { day: 28, status: 'weekend' }, { day: 29, status: 'present' }, { day: 30, status: 'present' }
        ];
        
        function selectRole(role) {
            selectedRole = role;
            document.querySelectorAll('.role-btn').forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');
            
            const authBtn = document.getElementById('authBtn');
            if (role === 'admin') {
                authBtn.classList.add('admin-btn');
                authBtn.textContent = 'Войти как Администратор';
                document.getElementById('emailInput').value = 'admin@school.ru';
                document.getElementById('passwordInput').value = '';
            } else {
                authBtn.classList.remove('admin-btn');
                authBtn.textContent = 'Войти';
                document.getElementById('emailInput').value = '';
                document.getElementById('passwordInput').value = '';
            }
        }
        
        function login() {
            const email = document.getElementById('emailInput').value;
            const password = document.getElementById('passwordInput').value;
            
            if (!email || !password) {
                alert('Заполните все поля');
                return;
            }
            
            // Check admin credentials
            if (selectedRole === 'admin') {
                if (email === ADMIN_CREDENTIALS.email && password === ADMIN_CREDENTIALS.password) {
                    isAdmin = true;
                    currentUser = {
                        id: 'admin',
                        email: email,
                        name: 'Администратор',
                        avatar: '👨‍🏫',
                        role: 'admin'
                    };
                } else {
                    alert('Неверные данные администратора!\n\nПравильные данные:\nEmail: admin@school.ru\nПароль: admin123');
                    return;
                }
            } else {
                // Regular user
                isAdmin = false;
                currentUser = {
                    id: Date.now(),
                    email: email,
                    name: email.split('@')[0],
                    avatar: '👤',
                    role: 'user'
                };
            }
            
            // Update UI
            document.getElementById('userEmail').textContent = currentUser.name;
            document.getElementById('userRoleBadge').innerHTML = isAdmin ? 
                '<span class="admin-badge">АДМИН</span>' : 
                '<span class="user-badge">УЧЕНИК</span>';
            
            if (isAdmin) {
                document.getElementById('adminIndicator').classList.add('active');
                document.getElementById('studentSelector').classList.remove('hidden');
                document.getElementById('adminControls').classList.remove('hidden');
            }
            
            document.getElementById('authScreen').style.display = 'none';
            document.getElementById('mainApp').style.display = 'flex';
            
            initWebSocket();
            renderChats();
            initJournal();
        }
        
        // ==================== JOURNAL ADMIN FUNCTIONS ====================
        
        function selectStudent(index) {
            currentStudentIndex = index;
            document.querySelectorAll('.student-chip').forEach((chip, i) => {
                chip.classList.toggle('active', i === index);
            });
            document.getElementById('currentStudentName').textContent = '- ' + students[index].name;
            renderGrades();
            renderAttendance();
        }
        
        function initJournal() {
            if (isAdmin) {
                selectStudent(0);
            } else {
                document.getElementById('currentStudentName').textContent = '';
            }
            renderGrades();
            renderAttendance();
            renderHomework();
            updateStats();
        }
        
        function renderGrades() {
            const tbody = document.getElementById('gradesTableBody');
            tbody.innerHTML = subjects.map((subj, index) => {
                const avg = (subj.grades.reduce((a, b) => a + b, 0) / subj.grades.length).toFixed(1);
                const trend = subj.grades[subj.grades.length - 1] >= subj.grades[subj.grades.length - 2] ? '📈' : '📉';
                
                const clickHandler = isAdmin ? `onclick="openGradeEditor(${index})"` : '';
                const cursorStyle = isAdmin ? 'cursor: pointer;' : '';
                
                return `
                    <tr>
                        <td>
                            <div class="subject-name">
                                <div class="subject-icon" style="background: ${subj.color}20; color: ${subj.color};">${subj.icon}</div>
                                ${subj.name}
                            </div>
                        </td>
                        <td><span class="grade-badge grade-${subj.current}" ${clickHandler} style="${cursorStyle}">${subj.current}</span></td>
                        <td>
                            ${subj.grades.map((g, i) => `
                                <span class="grade-badge grade-${g}" 
                                      style="width: 28px; height: 28px; line-height: 28px; font-size: 12px; margin-right: 5px; ${isAdmin ? 'cursor: pointer;' : ''}"
                                      ${isAdmin ? `onclick="openGradeEditor(${index}, ${i})"` : ''}>
                                    ${g}
                                </span>
                            `).join('')}
                            ${isAdmin ? `<button class="edit-btn add" onclick="addGrade(${index})" style="margin-left: 10px;">+</button>` : ''}
                        </td>
                        <td><strong>${avg}</strong></td>
                        <td>${trend}</td>
                    </tr>
                `;
            }).join('');
        }
        
        function openGradeEditor(subjectIndex, gradeIndex = null) {
            editingGrade = { subjectIndex, gradeIndex };
            document.getElementById('gradeModal').classList.add('active');
        }
        
        function selectGrade(grade) {
            document.querySelectorAll('.grade-option').forEach(opt => opt.classList.remove('selected'));
            document.querySelector(`.grade-option[data-grade="${grade}"]`).classList.add('selected');
            editingGrade.value = grade;
        }
        
        function saveGrade() {
            if (editingGrade && editingGrade.value) {
                const { subjectIndex, gradeIndex } = editingGrade;
                if (gradeIndex !== null) {
                    subjects[subjectIndex].grades[gradeIndex] = editingGrade.value;
                } else {
                    subjects[subjectIndex].current = editingGrade.value;
                }
                renderGrades();
                updateStats();
                closeGradeModal();
            }
        }
        
        function addGrade(subjectIndex) {
            const newGrade = prompt('Введите оценку (2-5):');
            if (newGrade && [2, 3, 4, 5].includes(parseInt(newGrade))) {
                subjects[subjectIndex].grades.push(parseInt(newGrade));
                renderGrades();
                updateStats();
            }
        }
        
        function closeGradeModal() {
            document.getElementById('gradeModal').classList.remove('active');
            editingGrade = null;
        }
        
        function renderAttendance() {
            const calendar = document.getElementById('attendanceCalendar');
            calendar.innerHTML = attendanceData.map((day, index) => {
                if (day.status === 'weekend') {
                    return `<div class="calendar-day" style="background: transparent; cursor: default;"><span class="day-number" style="color: #242f3d;">${day.day}</span></div>`;
                }
                
                const clickHandler = isAdmin ? `onclick="toggleAttendance(${index})"` : '';
                const cursorStyle = isAdmin ? 'cursor: pointer;' : '';
                
                return `
                    <div class="calendar-day ${day.status}" ${clickHandler} style="${cursorStyle}">
                        <span class="day-number">${day.day}</span>
                    </div>
                `;
            }).join('');
        }
        
        function toggleAttendance(index) {
            if (!isAdmin) return;
            
            const statuses = ['present', 'absent', 'late'];
            const currentIndex = statuses.indexOf(attendanceData[index].status);
            const nextIndex = (currentIndex + 1) % statuses.length;
            attendanceData[index].status = statuses[nextIndex];
            
            renderAttendance();
            updateStats();
        }
        
        function saveAllChanges() {
            alert('✅ Все изменения сохранены!\n\nОценки и посещаемость обновлены в системе.');
        }
        
        function cancelEdit() {
            if (confirm('Отменить все несохраненные изменения?')) {
                location.reload();
            }
        }
        
        function renderHomework() {
            const list = document.getElementById('homeworkList');
            list.innerHTML = homework.map(hw => {
                const statusText = {
                    'pending': '⏳ Ожидает выполнения',
                    'submitted': '✅ Отправлено',
                    'checked': `✓ Проверено (${hw.grade})`,
                    'overdue': '❌ Просрочено'
                };
                
                const statusClass = `status-${hw.status}`;
                const subject = subjects.find(s => s.name === hw.subject);
                
                return `
                    <div class="homework-item animate-in">
                        <div class="homework-info">
                            <div class="homework-subject">
                                <span style="color: ${subject.color};">${subject.icon}</span>
                                ${hw.subject}
                                <span class="homework-status ${statusClass}">${statusText[hw.status]}</span>
                            </div>
                            <div class="homework-text">${hw.text}</div>
                            <div class="homework-meta">
                                <span>📅 Дедлайн: ${hw.date}</span>
                                ${hw.submitted ? `<span>📤 Сдано: ${hw.submitted}</span>` : ''}
                            </div>
                        </div>
                        <div class="homework-actions">
                            ${hw.status === 'pending' ? `
                                <button class="hw-btn hw-btn-primary" onclick="submitHomework(${hw.id})">Сдать</button>
                            ` : ''}
                            ${isAdmin ? `
                                <button class="hw-btn" style="background: #e74c3c;" onclick="deleteHomework(${hw.id})">Удалить</button>
                            ` : ''}
                        </div>
                    </div>
                `;
            }).join('');
        }
        
        function deleteHomework(id) {
            if (confirm('Удалить это задание?')) {
                homework = homework.filter(h => h.id !== id);
                renderHomework();
                updateStats();
            }
        }
        
        function updateStats() {
            const allGrades = subjects.flatMap(s => s.grades);
            const avg = (allGrades.reduce((a, b) => a + b, 0) / allGrades.length).toFixed(1);
            document.getElementById('avgGrade').textContent = avg;
            
            const present = attendanceData.filter(d => d.status === 'present').length;
            const total = attendanceData.filter(d => d.status !== 'weekend').length;
            const rate = Math.round((present / total) * 100);
            document.getElementById('attendanceRate').textContent = rate + '%';
            
            const pending = homework.filter(h => h.status === 'pending').length;
            document.getElementById('pendingHw').textContent = pending;
            
            const completed = homework.filter(h => h.status === 'checked' || h.status === 'submitted').length;
            document.getElementById('completedHw').textContent = completed;
        }
        
        function showJournalSection(section) {
            document.querySelectorAll('.journal-section').forEach(s => s.classList.add('hidden'));
            
            if (section === 'all') {
                document.getElementById('gradesSection').classList.remove('hidden');
                document.getElementById('attendanceSection').classList.remove('hidden');
                document.getElementById('homeworkSection').classList.remove('hidden');
            } else if (section === 'grades') {
                document.getElementById('gradesSection').classList.remove('hidden');
            } else if (section === 'attendance') {
                document.getElementById('attendanceSection').classList.remove('hidden');
            } else if (section === 'homework') {
                document.getElementById('homeworkSection').classList.remove('hidden');
            }
            
            document.querySelectorAll('.journal-filters .filter-btn').forEach(btn => {
                btn.classList.remove('active');
            });
            event.target.classList.add('active');
        }
        
        function toggleAddHomework() {
            if (!isAdmin) {
                alert('Только администратор может добавлять задания!');
                return;
            }
            const form = document.getElementById('addHwForm');
            form.classList.toggle('active');
        }
        
        function addHomework() {
            const subject = document.getElementById('hwSubject').value;
            const date = document.getElementById('hwDate').value;
            const text = document.getElementById('hwText').value;
            
            if (!date || !text) {
                alert('Заполните все поля');
                return;
            }
            
            homework.unshift({
                id: Date.now(),
                subject,
                text,
                date,
                status: 'pending',
                submitted: null
            });
            
            toggleAddHomework();
            renderHomework();
            updateStats();
            
            document.getElementById('hwText').value = '';
            document.getElementById('hwDate').value = '';
        }
        
        function submitHomework(id) {
            const hw = homework.find(h => h.id === id);
            if (hw) {
                hw.status = 'submitted';
                hw.submitted = new Date().toISOString().split('T')[0];
                renderHomework();
                updateStats();
            }
        }
        
        function toggleGradeFilter() {
            alert('Фильтр по предметам (демо)');
        }
        
        // ==================== CHAT FUNCTIONS ====================
        
        const tabs = document.querySelectorAll('.tab');
        tabs.forEach(tab => {
            tab.addEventListener('click', () => {
                tabs.forEach(t => t.classList.remove('active'));
                tab.classList.add('active');
                const tabName = tab.dataset.tab;
                
                document.getElementById('chatsList').classList.add('hidden');
                document.getElementById('callsList').classList.add('hidden');
                
                if (tabName === 'chats') {
                    document.getElementById('chatsList').classList.remove('hidden');
                    document.getElementById('chatArea').classList.remove('hidden');
                    document.getElementById('journalArea').classList.add('hidden');
                } else if (tabName === 'calls') {
                    document.getElementById('callsList').classList.remove('hidden');
                    document.getElementById('chatArea').classList.remove('hidden');
                    document.getElementById('journalArea').classList.add('hidden');
                    renderCalls();
                } else if (tabName === 'journal') {
                    document.getElementById('chatArea').classList.add('hidden');
                    document.getElementById('journalArea').classList.remove('hidden');
                    initJournal();
                }
            });
        });
        
        function renderChats() {
            const chatsList = document.getElementById('chatsList');
            chatsList.innerHTML = users.map(user => `
                <div class="list-item" onclick="openChat(${user.id})">
                    <div class="avatar">${user.avatar}</div>
                    <div class="item-info">
                        <div class="item-name">${user.name}</div>
                        <div class="item-preview">${getLastMessage(user.id)}</div>
                    </div>
                    <div class="item-meta">
                        <div class="item-time">${getLastTime(user.id)}</div>
                        ${getUnreadCount(user.id) > 0 ? `<span class="unread">${getUnreadCount(user.id)}</span>` : ''}
                    </div>
                </div>
            `).join('');
        }
        
        function getLastMessage(userId) {
            const msgs = messages[userId] || [];
            if (msgs.length === 0) return 'Нет сообщений';
            const last = msgs[msgs.length - 1];
            return last.type === 'voice' ? '🎤 Голосовое сообщение' : last.text;
        }
        
        function getLastTime(userId) {
            const msgs = messages[userId] || [];
            if (msgs.length === 0) return '';
            return new Date(msgs[msgs.length - 1].time).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        }
        
        function getUnreadCount(userId) {
            return Math.floor(Math.random() * 3);
        }
        
        function openChat(userId) {
            currentChat = users.find(u => u.id === userId);
            document.getElementById('emptyState').classList.add('hidden');
            document.getElementById('chatHeader').classList.remove('hidden');
            document.getElementById('messages').classList.remove('hidden');
            document.getElementById('inputArea').classList.remove('hidden');
            
            document.getElementById('chatName').textContent = currentChat.name;
            document.getElementById('chatAvatar').textContent = currentChat.avatar;
            
            renderMessages();
        }
        
        function renderMessages() {
            const msgs = messages[currentChat.id] || [];
            const container = document.getElementById('messages');
            container.innerHTML = msgs.map(msg => {
                if (msg.type === 'voice') {
                    return renderVoiceMessage(msg);
                }
                return `
                    <div class="message ${msg.sender === currentUser.id ? 'outgoing' : 'incoming'}">
                        ${msg.sender !== currentUser.id ? `<div class="message-sender">${currentChat.name}</div>` : ''}
                        <div>${msg.text}</div>
                        <div class="message-time">${new Date(msg.time).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</div>
                    </div>
                `;
            }).join('');
            container.scrollTop = container.scrollHeight;
        }
        
        function renderVoiceMessage(msg) {
            const bars = Array(20).fill(0).map((_, i) => 
                `<div class="voice-bar" style="height: ${Math.random() * 20 + 5}px; animation-delay: ${i * 0.1}s"></div>`
            ).join('');
            
            return `
                <div class="message ${msg.sender === currentUser.id ? 'outgoing' : 'incoming'}">
                    ${msg.sender !== currentUser.id ? `<div class="message-sender">${currentChat.name}</div>` : ''}
                    <div class="voice-message">
                        <button class="voice-play" onclick="playVoice(this, '${msg.audioUrl}')">▶</button>
                        <div class="voice-wave">${bars}</div>
                        <span class="voice-duration">${msg.duration}s</span>
                    </div>
                    <div class="message-time">${new Date(msg.time).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</div>
                </div>
            `;
        }
        
        // Message input handlers
        const messageInput = document.getElementById('messageInput');
        const sendBtn = document.getElementById('sendBtn');
        const voiceBtn = document.getElementById('voiceBtn');
        
        messageInput.addEventListener('input', () => {
            if (messageInput.value.trim()) {
                sendBtn.classList.remove('hidden');
                voiceBtn.classList.add('hidden');
            } else {
                sendBtn.classList.add('hidden');
                voiceBtn.classList.remove('hidden');
            }
        });
        
        sendBtn.addEventListener('click', sendMessage);
        messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });
        
        function sendMessage() {
            const text = messageInput.value.trim();
            if (!text || !currentChat) return;
            
            if (!messages[currentChat.id]) messages[currentChat.id] = [];
            messages[currentChat.id].push({
                sender: currentUser.id,
                text,
                time: Date.now()
            });
            
            messageInput.value = '';
            sendBtn.classList.add('hidden');
            voiceBtn.classList.remove('hidden');
            renderMessages();
            renderChats();
            
            setTimeout(() => {
                messages[currentChat.id].push({
                    sender: currentChat.id,
                    text: 'Отлично! 👍',
                    time: Date.now()
                });
                renderMessages();
                renderChats();
            }, 2000);
        }
        
        // Voice messages
        voiceBtn.addEventListener('click', async () => {
            if (!isRecording) {
                try {
                    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                    mediaRecorder = new MediaRecorder(stream);
                    audioChunks = [];
                    
                    mediaRecorder.ondataavailable = (e) => {
                        audioChunks.push(e.data);
                    };
                    
                    mediaRecorder.onstop = () => {
                        const audioBlob = new Blob(audioChunks, { type: 'audio/webm' });
                        const audioUrl = URL.createObjectURL(audioBlob);
                        const duration = Math.floor(Math.random() * 30) + 5;
                        
                        if (!messages[currentChat.id]) messages[currentChat.id] = [];
                        messages[currentChat.id].push({
                            sender: currentUser.id,
                            type: 'voice',
                            audioUrl,
                            duration,
                            time: Date.now()
                        });
                        
                        renderMessages();
                        renderChats();
                    };
                    
                    mediaRecorder.start();
                    isRecording = true;
                    voiceBtn.classList.add('recording');
                    voiceBtn.textContent = '⏹';
                } catch (err) {
                    alert('Нет доступа к микрофону');
                }
            } else {
                mediaRecorder.stop();
                mediaRecorder.stream.getTracks().forEach(track => track.stop());
                isRecording = false;
                voiceBtn.classList.remove('recording');
                voiceBtn.textContent = '🎤';
            }
        });
        
        function playVoice(btn, url) {
            const audio = new Audio(url);
            audio.play();
            btn.textContent = '⏸';
            audio.onended = () => {
                btn.textContent = '▶';
            };
        }
        
        // Calls
        const callOverlay = document.getElementById('callOverlay');
        
        document.getElementById('audioCallBtn').addEventListener('click', () => startCall('audio'));
        document.getElementById('videoCallBtn').addEventListener('click', () => startCall('video'));
        document.getElementById('endCallBtn').addEventListener('click', endCall);
        
        function startCall(type) {
            callOverlay.classList.add('active');
            document.getElementById('callName').textContent = currentChat.name;
            document.getElementById('callAvatar').textContent = currentChat.avatar;
            document.getElementById('callStatus').textContent = type === 'audio' ? 'Аудиозвонок...' : 'Видеозвонок...';
            
            setTimeout(() => {
                document.getElementById('callStatus').classList.add('hidden');
                document.getElementById('callTimer').classList.remove('hidden');
                startCallTimer();
            }, 2000);
            
            calls.unshift({
                user: currentChat,
                type: 'outgoing',
                callType: type,
                time: Date.now(),
                duration: 0
            });
        }
        
        function startCallTimer() {
            callSeconds = 0;
            callTimer = setInterval(() => {
                callSeconds++;
                const mins = Math.floor(callSeconds / 60).toString().padStart(2, '0');
                const secs = (callSeconds % 60).toString().padStart(2, '0');
                document.getElementById('callTimer').textContent = `${mins}:${secs}`;
            }, 1000);
        }
        
        function endCall() {
            if (callTimer) {
                clearInterval(callTimer);
                calls[0].duration = callSeconds;
            }
            callOverlay.classList.remove('active');
            document.getElementById('callStatus').classList.remove('hidden');
            document.getElementById('callTimer').classList.add('hidden');
            callTimer = null;
        }
        
        function renderCalls() {
            const callsList = document.getElementById('callsList');
            callsList.innerHTML = calls.map(call => {
                const callTypeIcon = call.callType === 'audio' ? '📞' : '📹';
                const typeClass = call.type;
                const time = new Date(call.time).toLocaleString();
                const duration = call.duration > 0 ? `${Math.floor(call.duration / 60)}:${(call.duration % 60).toString().padStart(2, '0')}` : 'пропущен';
                
                return `
                    <div class="list-item">
                        <div class="call-icon ${typeClass}">${callTypeIcon}</div>
                        <div class="item-info">
                            <div class="item-name">${call.user.name}</div>
                            <div class="call-type">${call.type === 'outgoing' ? 'Исходящий' : 'Входящий'} • ${duration}</div>
                        </div>
                        <div class="item-meta">
                            <div class="item-time">${time}</div>
                        </div>
                    </div>
                `;
            }).join('') || '<div style="padding: 20px; text-align: center; color: #6c7883;">Нет звонков</div>';
        }
        
        function initWebSocket() {
            console.log('WebSocket connected');
        }
        
        // Demo messages
        messages[1] = [
            { sender: 1, text: 'Привет! Как дела?', time: Date.now() - 3600000 },
            { sender: 'me', text: 'Отлично, спасибо!', time: Date.now() - 3500000 }
        ];
    </script>
</body>
</html>
