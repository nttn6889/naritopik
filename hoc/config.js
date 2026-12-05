// =====================================================================
//  CẤU HÌNH — cô chỉ cần sửa file này (xem HUONG-DAN-CAI-DAT.md, bước 2 và 4)
// =====================================================================
export const CONFIG = {
  SITE_NAME: "Nari TOPIK",
  SITE_TAGLINE: "Học tiếng Hàn cùng Cô Ngân — Hàn Ngữ Nari",

  // Supabase > Project Settings > API Keys (publishable key — công khai được)
  SUPABASE_URL: "https://gkkzygwaarwsulvewjiu.supabase.co",
  SUPABASE_ANON_KEY: "sb_publishable_0bRx5GxNtMNcO47T5Z9bXQ_0HA2s6P_",

  // Tài khoản ngân hàng nhận tiền (phải là tài khoản đã liên kết với SePay)
  BANK: {
    BANK_CODE: "VietinBank",        // tên ngân hàng theo SePay: MBBank, Vietcombank, ACB, TPBank, BIDV, VietinBank...
    ACCOUNT_NO: "101872781770",
    ACCOUNT_NAME: "NGUYEN THI THUY NGAN",
    // VietinBank qua SePay: nội dung CK BẮT BUỘC bắt đầu bằng SEVQR thì SePay mới nhận được
    PREFIX: "SEVQR",
  },

  CONTACT: { ZALO: "https://zalo.me/0399214554", FACEBOOK: "https://naritopik.com/ve-co/" },
};
