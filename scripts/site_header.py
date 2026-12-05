# -*- coding: utf-8 -*-
"""
Shared canonical WE ZIP site header builder and repository-wide synchronizer.
Uses clean extensionless URLs (/salary, /blog, etc.) matching vercel.json cleanUrls: true.
"""

import datetime
import glob
import os
import re

KST = datetime.timezone(datetime.timedelta(hours=9))


def get_today_kst_dot():
    """Return current KST date formatted as YYYY.MM.DD."""
    return datetime.datetime.now(KST).strftime("%Y.%m.%d")


def get_active_section(filename):
    """Map an HTML filename to its top navigation section key."""
    base = os.path.basename(filename or "").lower()
    if base == "gov-finder.html":
        return "gov_finder"
    if base == "blog.html" or base.startswith("blog-"):
        return "blog"
    if base in ("salary.html", "hourly-wage.html", "unemployment.html", "severance.html", "annual-leave.html"):
        return "salary"
    if base in ("real-transfer-tax.html", "real-loan.html", "hug-guarantee.html", "real-estate.html"):
        return "realestate"
    if base in ("gov-rent.html", "gov-parent.html", "gov-subsidy.html", "gov-median.html"):
        return "welfare"
    if base in ("loan-dsr.html", "savings.html", "youth-leap.html", "dutch-pay.html"):
        return "finance"
    return "home"


def build_unified_header(filename="index.html", indent="    ", update_date=None):
    """Return the unified WE ZIP global header HTML with clean URLs and Magazine at the end."""
    sec = get_active_section(filename)
    date_dot = update_date or get_today_kst_dot()

    gov_desktop_cls = (
        "bg-blue-600 text-white border-blue-500 shadow-xs"
        if sec == "gov_finder"
        else "text-slate-200 hover:text-white hover:bg-slate-800 border-slate-700 bg-slate-800/60"
    )
    gov_mobile_cls = (
        "bg-blue-600 text-white border-blue-500 shadow-xs"
        if sec == "gov_finder"
        else "bg-slate-800 text-slate-200 hover:text-white border-slate-700"
    )
    blog_cls = (
        "text-white bg-blue-600 border border-blue-400 font-extrabold shadow-xs"
        if sec == "blog"
        else "text-sky-300 bg-blue-950/80 border border-sky-400/40 hover:bg-blue-600 hover:text-white"
    )
    sal_cls = "text-white bg-slate-800" if sec == "salary" else "text-slate-200 hover:text-white hover:bg-slate-800"
    re_cls = "text-white bg-slate-800" if sec == "realestate" else "text-slate-200 hover:text-white hover:bg-slate-800"
    wel_cls = "text-white bg-slate-800" if sec == "welfare" else "text-slate-200 hover:text-white hover:bg-slate-800"
    fin_cls = "text-white bg-slate-800" if sec == "finance" else "text-slate-200 hover:text-white hover:bg-slate-800"

    raw = f"""<!-- 포털 최상단 슬림 바 -->
<header class="bg-[#1E293B] text-white sticky top-0 z-50 shadow-md select-none">
    <div class="max-w-7xl mx-auto px-3 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-2">
        <div class="flex items-center gap-4 lg:gap-7 h-full">
            <a href="/" class="flex items-center gap-2 sm:gap-2.5 shrink-0 group" aria-label="WE ZIP 홈으로 이동">
                <div class="w-10 h-10 rounded-xl bg-blue-600 group-hover:bg-blue-500 flex items-center justify-center text-white shadow-sm transition">
                    <svg class="svg-icon w-5 h-5 text-white stroke-[2.2]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M3 9.5L12 3l9 6.5v10a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 19.5v-10z"></path>
                        <polyline points="9 21 9 12 15 12 15 21"></polyline>
                    </svg>
                </div>
                <div class="flex items-center gap-1.5">
                    <span class="font-black text-lg sm:text-xl tracking-tight text-white notranslate whitespace-nowrap" translate="no">WE <span class="text-blue-400">ZIP</span></span>
                    <span class="text-[11px] font-medium text-blue-300 px-2 py-0.5 bg-blue-950/80 rounded-full border border-blue-500/40 whitespace-nowrap">무료 계산기</span>
                </div>
            </a>

            <!-- PC 주메뉴 (머니 매거진은 우측 끝 배치) -->
            <nav class="hidden md:flex items-center gap-0.5 lg:gap-1 xl:gap-2 h-full text-xs lg:text-sm font-bold whitespace-nowrap">
                <a href="/gov-finder" class="whitespace-nowrap shrink-0 px-2 lg:px-2.5 py-1.5 rounded-lg {gov_desktop_cls} transition flex items-center gap-1 font-bold border">
                    <svg class="svg-icon w-3.5 h-3.5 text-slate-300" viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
                    <span>지원금 찾기</span>
                </a>

                <!-- 1. 급여·소득 -->
                <div class="relative group h-full flex items-center">
                    <button type="button" class="whitespace-nowrap shrink-0 px-2 lg:px-2.5 py-1.5 rounded-lg {sal_cls} transition flex items-center gap-1">
                        <span>급여·소득</span>
                        <svg class="svg-icon w-3 h-3 text-slate-400 group-hover:rotate-180 transition-transform" viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="absolute left-0 top-full pt-1 hidden group-hover:block z-50 w-64 animate-in fade-in">
                        <div class="bg-white rounded-xl shadow-xl border border-slate-200 py-2 text-slate-800 text-sm font-medium">
                            <a href="/salary" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span class="font-bold">연봉 계산기</span>
                                <span class="text-[11px] text-slate-700 bg-slate-100 px-1.5 py-0.5 rounded font-bold">실수령액</span>
                            </a>
                            <a href="/hourly-wage" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>알바·최저시급 계산기</span>
                                <span class="text-[11px] text-slate-500">10,320원</span>
                            </a>
                            <a href="/unemployment" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span class="font-bold">퇴사자 실업급여 계산기</span>
                                <span class="text-[11px] text-slate-700 bg-slate-100 px-1.5 py-0.5 rounded font-bold">1일 68,100</span>
                            </a>
                            <a href="/severance" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>퇴직금 계산기</span>
                                <span class="text-[11px] text-slate-500">퇴직소득세</span>
                            </a>
                            <a href="/annual-leave" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>연차 일수·수당 계산기</span>
                                <span class="text-[11px] text-slate-500">미사용 수당</span>
                            </a>
                        </div>
                    </div>
                </div>

                <!-- 2. 부동산 -->
                <div class="relative group h-full flex items-center">
                    <button type="button" class="whitespace-nowrap shrink-0 px-2 lg:px-2.5 py-1.5 rounded-lg {re_cls} transition flex items-center gap-1">
                        <span>부동산</span>
                        <svg class="svg-icon w-3 h-3 text-slate-400 group-hover:rotate-180 transition-transform" viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="absolute left-0 top-full pt-1 hidden group-hover:block z-50 w-64 animate-in fade-in">
                        <div class="bg-white rounded-xl shadow-xl border border-slate-200 py-2 text-slate-800 text-sm font-medium">
                            <a href="/real-transfer-tax" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span class="font-bold">내 집 양도세 계산기</span>
                                <span class="text-[11px] text-slate-700 bg-slate-100 px-1.5 py-0.5 rounded font-bold">12억 비과세</span>
                            </a>
                            <a href="/real-loan" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>버팀목 전세대출 조회</span>
                                <span class="text-[11px] text-slate-500">연 1.8%</span>
                            </a>
                            <a href="/hug-guarantee" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>HUG 전세보증보험 계산기</span>
                                <span class="text-[11px] text-slate-500">126% 룰</span>
                            </a>
                            <a href="/real-estate" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>부동산 복비·취득세 계산기</span>
                                <span class="text-[11px] text-slate-500">국토부 상한</span>
                            </a>
                        </div>
                    </div>
                </div>

                <!-- 3. 복지·지원 -->
                <div class="relative group h-full flex items-center">
                    <button type="button" class="whitespace-nowrap shrink-0 px-2 lg:px-2.5 py-1.5 rounded-lg {wel_cls} transition flex items-center gap-1">
                        <span>복지·지원</span>
                        <svg class="svg-icon w-3 h-3 text-slate-400 group-hover:rotate-180 transition-transform" viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="absolute left-0 top-full pt-1 hidden group-hover:block z-50 w-64 animate-in fade-in">
                        <div class="bg-white rounded-xl shadow-xl border border-slate-200 py-2 text-slate-800 text-sm font-medium">
                            <a href="/gov-finder" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span class="font-bold text-blue-600">맞춤 지원금 & 정책 찾기</span>
                                <span class="text-[11px] text-slate-700 bg-slate-100 px-1.5 py-0.5 rounded font-bold">통합 조회</span>
                            </a>
                            <a href="/gov-rent" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span class="font-bold">청년월세 지원 대상조회</span>
                                <span class="text-[11px] text-slate-500">월 20만·24개월</span>
                            </a>
                            <a href="/gov-parent" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>부모급여·아동수당 조회</span>
                                <span class="text-[11px] text-slate-500">만 9세 확대</span>
                            </a>
                            <a href="/gov-subsidy" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>근로장려금 수급 조회</span>
                                <span class="text-[11px] text-slate-500">최대 330만</span>
                            </a>
                            <a href="/gov-median" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>기준 중위소득 판정기</span>
                                <span class="text-[11px] text-slate-500">4대 급여</span>
                            </a>
                        </div>
                    </div>
                </div>

                <!-- 4. 대출·금융 -->
                <div class="relative group h-full flex items-center">
                    <button type="button" class="whitespace-nowrap shrink-0 px-2 lg:px-2.5 py-1.5 rounded-lg {fin_cls} transition flex items-center gap-1">
                        <span>대출·금융</span>
                        <svg class="svg-icon w-3 h-3 text-slate-400 group-hover:rotate-180 transition-transform" viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="absolute left-0 top-full pt-1 hidden group-hover:block z-50 w-64 animate-in fade-in">
                        <div class="bg-white rounded-xl shadow-xl border border-slate-200 py-2 text-slate-800 text-sm font-medium">
                            <a href="/loan-dsr" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span class="font-bold">대출이자 & DSR 계산기</span>
                                <span class="text-[11px] text-slate-700 bg-slate-100 px-1.5 py-0.5 rounded font-bold">3단계</span>
                            </a>
                            <a href="/savings" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>예·적금 만기이자 계산기</span>
                                <span class="text-[11px] text-slate-500">비과세 비교</span>
                            </a>
                            <a href="/youth-leap" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>청년도약계좌 만기금 조회</span>
                                <span class="text-[11px] text-slate-500">기여금 매칭</span>
                            </a>
                            <a href="/dutch-pay" class="flex items-center justify-between px-4 py-2.5 hover:bg-slate-50 hover:text-blue-600 transition">
                                <span>더치페이 N빵 계산기</span>
                                <span class="text-[11px] text-slate-500">1초 정산</span>
                            </a>
                        </div>
                    </div>
                </div>

                <!-- 5. 머니 매거진 (최우측 별도 강조 메뉴) -->
                <a href="/blog" class="whitespace-nowrap shrink-0 px-2.5 lg:px-3 py-1.5 rounded-lg {blog_cls} transition ml-1">머니 매거진</a>
            </nav>
        </div>

        <!-- 우측 (PC): 2026 법령·지원금 기준 최신 업데이트 일자 배지 -->
        <div class="hidden md:flex items-center shrink-0">
            <a href="/about" title="위집 공공데이터 팩트체크 기준 및 운영 정보" class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-slate-800/90 hover:bg-slate-800 border border-slate-700 text-[11px] font-semibold text-slate-300 hover:text-white transition whitespace-nowrap">
                <span class="w-1.5 h-1.5 rounded-full bg-blue-400"></span>
                <span class="hidden lg:inline text-slate-400">법령·고시 점검</span>
                <span class="hidden lg:inline text-slate-600">|</span>
                <span><strong class="font-bold text-white" data-wezip-updated>{date_dot}</strong></span>
            </a>
        </div>

        <!-- 우측 (모바일) -->
        <div class="flex items-center gap-1.5 md:hidden shrink-0">
            <a href="/gov-finder" class="whitespace-nowrap shrink-0 px-2.5 py-1.5 rounded-lg {gov_mobile_cls} transition flex items-center gap-1 font-bold text-xs border">
                <svg class="svg-icon w-3.5 h-3.5 text-slate-300" viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
                <span>지원금 찾기</span>
            </a>
            <button type="button" id="mobileMenuBtn" onclick="toggleMobileNav()" class="p-2 rounded-xl bg-slate-800 text-slate-200 hover:text-white border border-slate-700 transition" aria-label="메뉴 열기">
                <svg class="svg-icon w-5 h-5" viewBox="0 0 24 24">
                    <line x1="3" y1="12" x2="21" y2="12"></line>
                    <line x1="3" y1="6" x2="21" y2="6"></line>
                    <line x1="3" y1="18" x2="21" y2="18"></line>
                </svg>
            </button>
        </div>
    </div>

    <!-- 모바일 상시 노출 주메뉴 바 (머니 매거진 맨 뒤 배치) -->
    <nav aria-label="모바일 주요 메뉴" class="md:hidden border-t border-slate-800/90 bg-[#172033]">
        <div class="max-w-7xl mx-auto px-3 py-2 flex items-center justify-between sm:justify-start gap-1.5 overflow-x-auto whitespace-nowrap text-[13px] font-bold [&::-webkit-scrollbar]:hidden" style="scrollbar-width: none; -ms-overflow-style: none;">
            <a href="/salary" class="shrink-0 px-2.5 py-1.5 rounded-lg {sal_cls} transition">급여·소득</a>
            <a href="/real-transfer-tax" class="shrink-0 px-2.5 py-1.5 rounded-lg {re_cls} transition">부동산</a>
            <a href="/gov-median" class="shrink-0 px-2.5 py-1.5 rounded-lg {wel_cls} transition">복지·지원</a>
            <a href="/loan-dsr" class="shrink-0 px-2.5 py-1.5 rounded-lg {fin_cls} transition">대출·금융</a>
            <a href="/blog" class="shrink-0 px-2.5 py-1.5 rounded-lg {blog_cls} transition">머니 매거진</a>
        </div>
    </nav>

    <!-- 모바일 드롭다운 메뉴 -->
    <div id="mobileNavMenu" class="hidden md:hidden bg-[#0F172A] border-t border-slate-800 px-4 py-4 space-y-4 max-h-[80vh] overflow-y-auto animate-in slide-in-from-top duration-200">
        <div>
            <div class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">급여·소득</div>
            <div class="grid grid-cols-2 gap-2 text-xs">
                <a href="/salary" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-bold transition">연봉 계산기</a>
                <a href="/hourly-wage" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">알바·시급</a>
                <a href="/unemployment" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-bold transition">퇴사자 실업급여</a>
                <a href="/severance" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">퇴직금 계산기</a>
                <a href="/annual-leave" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition col-span-2">연차 일수·수당</a>
            </div>
        </div>
        <div>
            <div class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">부동산·주거</div>
            <div class="grid grid-cols-2 gap-2 text-xs">
                <a href="/real-transfer-tax" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-bold transition">내 집 양도세</a>
                <a href="/real-loan" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">버팀목 전세대출</a>
                <a href="/hug-guarantee" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">HUG 전세보증보험</a>
                <a href="/real-estate" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">부동산 복비·취득세</a>
            </div>
        </div>
        <div>
            <div class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">정부지원·복지</div>
            <div class="grid grid-cols-2 gap-2 text-xs">
                <a href="/gov-rent" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-bold transition">청년월세 지원조회</a>
                <a href="/gov-parent" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">부모급여·아동수당</a>
                <a href="/gov-subsidy" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">근로장려금 조회</a>
                <a href="/gov-median" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">기준 중위소득</a>
            </div>
        </div>
        <div>
            <div class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">대출·금융</div>
            <div class="grid grid-cols-2 gap-2 text-xs">
                <a href="/loan-dsr" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-bold transition">대출이자 & DSR</a>
                <a href="/savings" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">예·적금 만기이자</a>
                <a href="/youth-leap" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">청년도약계좌</a>
                <a href="/dutch-pay" class="p-2.5 rounded-lg bg-slate-800/80 hover:bg-blue-600 hover:text-white font-medium transition">더치페이 N빵</a>
            </div>
        </div>
        <div class="grid grid-cols-2 gap-2 pt-2 border-t border-slate-800">
            <a href="/gov-finder" class="p-2.5 rounded-lg bg-slate-800/90 border border-slate-700 text-slate-200 hover:text-white font-bold text-xs flex items-center justify-center gap-1.5">
                <span>지원금 찾기</span>
            </a>
            <a href="/blog" class="p-2.5 rounded-lg bg-blue-950/80 border border-sky-400/40 text-sky-300 hover:text-white font-bold text-xs flex items-center justify-center gap-1.5">
                <span>머니 매거진</span>
            </a>
        </div>
    </div>
</header>"""

    return "\n".join((indent + line if line else "") for line in raw.splitlines())


def build_unified_footer(indent="    "):
    """Return the unified WE ZIP global footer with official business E-E-A-T disclosure and clean URLs."""
    raw = """<footer class="bg-white border-t border-slate-200 py-9 text-center text-xs sm:text-sm text-slate-500 mt-14">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-3">
        <div class="font-black text-base text-slate-900 flex items-center justify-center gap-2">
            <span>WE ZIP (wezip.co.kr) - 생활금융·세무 정보 포털</span>
            <span class="text-xs font-bold text-slate-700 bg-slate-100 px-2 py-0.5 rounded border border-slate-200">무료 시뮬레이션</span>
        </div>
        <p class="font-medium text-slate-700">WE ZIP의 모든 계산기 및 정책 가이드는 회원가입이나 개인정보 수집 없이 브라우저 내에서 안전하게 무료로 제공됩니다.</p>
        <p class="text-xs text-slate-500">본 포털의 산출 결과는 관계 법령·고시를 바탕으로 제작된 참고용 모의 계산이며, 개별 계약 조건 및 과세관청·금융기관 최종 심사에 따라 실제 금액과 차이가 있을 수 있습니다.</p>

        <div class="flex flex-wrap items-center justify-center gap-3 text-xs text-slate-600 py-2 border-y border-slate-100 my-2">
            <a href="/about" class="hover:text-blue-600 font-semibold transition">서비스 소개 및 편집원칙</a>
            <span class="text-slate-300">·</span>
            <a href="/blog" class="hover:text-blue-600 font-semibold transition">머니 매거진</a>
            <span class="text-slate-300">·</span>
            <a href="/terms" class="hover:text-blue-600 font-semibold transition">이용약관 및 법적 면책</a>
            <span class="text-slate-300">·</span>
            <a href="/privacy" class="hover:text-blue-600 font-semibold transition">개인정보처리방침</a>
            <span class="text-slate-300">·</span>
            <a href="/contact" class="hover:text-blue-600 font-semibold transition">고객센터 &amp; 오류 제보</a>
        </div>

        <div class="text-[11px] sm:text-xs text-slate-500 leading-relaxed space-y-0.5 pt-1">
            <p>상호명: 안단테 | 대표자: 유명종 | 사업자등록번호: 847-62-00483 | 개인정보보호책임자: 유명종</p>
            <p>사업장 소재지: 제주특별자치도 서귀포시 성산읍 성산중앙로37번길 7, 1층 | 공식 문의: <a href="mailto:ymjcokr@naver.com" class="hover:text-blue-600 underline">ymjcokr@naver.com</a></p>
        </div>
        <p class="pt-1 text-xs text-slate-400">© 2026 안단테 (WE ZIP). All rights reserved.</p>
    </div>
</footer>"""
    return "\n".join((indent + line if line else "") for line in raw.splitlines())


def sync_all_html_headers(html_dir):
    """Replace the top site navigation <header> and bottom <footer> across every HTML file consistently."""
    files = sorted(glob.glob(os.path.join(html_dir, "*.html")))
    top_header_re = re.compile(r"(?:\s*<!--[^\n]*-->\s*)?<header\b[^>]*>.*?</header>", flags=re.S)
    footer_re = re.compile(r"<footer\b[^>]*>.*?</footer>", flags=re.S)
    updated = 0
    for path in files:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        body_m = re.search(r"<body\b[^>]*>", content)
        if not body_m:
            continue
        body_end = body_m.end()
        tail = content[body_end:]
        hdr_m = top_header_re.search(tail)
        if hdr_m and hdr_m.start() <= 600 and ("WE <span" in hdr_m.group(0) or "WE ZIP" in hdr_m.group(0)):
            replacement = "\n\n" + build_unified_header(os.path.basename(path))
            tail = tail[: hdr_m.start()] + replacement + tail[hdr_m.end() :]
        new_content = content[:body_end] + tail
        new_content = footer_re.sub(build_unified_footer("    "), new_content)
        if new_content != content:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_content)
            updated += 1
    return len(files), updated


if __name__ == "__main__":
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    total, count = sync_all_html_headers(base)
    print(f"Synced unified header & footer across {total} HTML files ({count} modified).")
