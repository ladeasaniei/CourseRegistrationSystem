// app.js
const express = require('express');
const app = express();
const PORT = process.env.PORT || 3000;

// middleware برای خواندن JSON
app.use(express.json());

// route تستی
app.get('/', (req, res) => {
  res.json({
    message: 'سرور Express کار می‌کند!',
    status: 'success'
  });
});

// راه‌اندازی سرور
app.listen(PORT, () => {
  console.log(`✅ سرور روی پورت ${PORT} اجرا شد`);
  console.log(`📱 آدرس: http://localhost:${PORT}`);
});

module.exports = app;