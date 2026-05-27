document.addEventListener('DOMContentLoaded', function () {
    checkLoginStatus();
    document.addEventListener('error', function(e) {
        if (e.target.tagName === 'IMG' && !e.target.dataset.fallback) {
            e.target.dataset.fallback = '1';
            e.target.style.background = 'linear-gradient(135deg, #0d9488 0%, #06b6d4 50%, #3b82f6 100%)';
            e.target.style.objectFit = 'contain';
            e.target.style.padding = '2rem';
            e.target.src = '/static/images/img_fallback.svg';
        }
    }, true);
});

function checkLoginStatus() {
    fetch('/api/auth/current_user')
        .then(r => r.json())
        .then(res => {
            if (res.code === 200) {
                const user = res.data;
                document.getElementById('userNav').classList.add('d-none');
                document.getElementById('userMenu').classList.remove('d-none');
                document.getElementById('navUsername').textContent = user.username;
                if (user.role === 'admin') {
                    document.getElementById('adminLink').style.display = '';
                }
            }
        })
        .catch(() => {});
}

function doLogout() {
    fetch('/api/auth/logout', { method: 'POST' })
        .then(() => { location.href = '/'; });
}

function doSearch(e) {
    e.preventDefault();
    const keyword = document.getElementById('globalSearch').value.trim();
    if (keyword) {
        location.href = '/destination?keyword=' + encodeURIComponent(keyword);
    }
}

function buildPagination(current, total, fn) {
    if (total <= 1) return '';
    let html = '<nav><ul class="pagination justify-content-center">';
    html += `<li class="page-item ${current <= 1 ? 'disabled' : ''}"><a class="page-link" href="#" onclick="${fn}(${current - 1});return false;">上一页</a></li>`;
    for (let i = 1; i <= total; i++) {
        if (i === 1 || i === total || (i >= current - 2 && i <= current + 2)) {
            html += `<li class="page-item ${i === current ? 'active' : ''}"><a class="page-link" href="#" onclick="${fn}(${i});return false;">${i}</a></li>`;
        } else if (i === current - 3 || i === current + 3) {
            html += '<li class="page-item disabled"><span class="page-link">...</span></li>';
        }
    }
    html += `<li class="page-item ${current >= total ? 'disabled' : ''}"><a class="page-link" href="#" onclick="${fn}(${current + 1});return false;">下一页</a></li>`;
    html += '</ul></nav>';
    return html;
}
