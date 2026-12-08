import Link from "next/link";
import Image from "next/image";
import {
  ArrowRight, Award, Bell, BookOpen, CalendarDays,
  CheckCircle2, ChevronRight, ClipboardCheck, Code2, FileText, FolderKanban,
  GraduationCap, LayoutDashboard, ListChecks, LockKeyhole, Megaphone, QrCode,
  Search, Settings, ShieldCheck, Sparkles, Trophy, UserRound, Users, Wallet,
  MessageSquare, BriefcaseBusiness, ChartNoAxesCombined,
} from "lucide-react";
import type { LucideIcon } from "lucide-react";
import type { ReactNode } from "react";

type Mode = "admin" | "member" | "membership";
type NavItem = { label: string; icon: LucideIcon; href?: string };
const adminGroups: { name: string; items: NavItem[] }[] = [
  {name:"Management", items:[{label:"Overview",icon:LayoutDashboard,href:"/admin"},{label:"Members",icon:Users},{label:"Applications",icon:ListChecks},{label:"Events & Workshops",icon:CalendarDays},{label:"Attendance",icon:ClipboardCheck},{label:"Announcements",icon:Megaphone,href:"/"}]},
  {name:"Club operations", items:[{label:"Projects",icon:FolderKanban},{label:"Learning Hub",icon:BookOpen},{label:"Competitions",icon:Trophy},{label:"Certificates",icon:Award},{label:"Finance",icon:Wallet},{label:"Feedback",icon:MessageSquare}]},
  {name:"System",items:[{label:"Analytics & Reports",icon:ChartNoAxesCombined},{label:"Roles & Permissions",icon:LockKeyhole},{label:"Audit Logs",icon:FileText},{label:"Settings",icon:Settings}]},
];
const memberGroups: { name: string; items: NavItem[] }[] = [
  {name:"Workspace",items:[{label:"Overview",icon:LayoutDashboard,href:"/dashboard"},{label:"My Membership",icon:QrCode,href:"/membership"},{label:"Announcements",icon:Megaphone},{label:"Events & Workshops",icon:CalendarDays},{label:"Learning Hub",icon:BookOpen},{label:"Projects",icon:FolderKanban},{label:"Coding Challenges",icon:Code2},{label:"Community",icon:Users},{label:"Career Hub",icon:BriefcaseBusiness},{label:"Leaderboard",icon:Trophy},{label:"Certificates",icon:Award}]},
  {name:"Account",items:[{label:"Settings",icon:Settings}]},
];
const events = [
  {title:"Cybersecurity Workshop",date:"09 Dec",venue:"Computer Lab 2",registered:42,capacity:50,status:"Open"},
  {title:"Python Coding Challenge",date:"12 Dec",venue:"Innovation Hub",registered:28,capacity:40,status:"Open"},
  {title:"Tech Career Networking",date:"18 Dec",venue:"Main Auditorium",registered:60,capacity:60,status:"Full"},
];
const panel = "rounded-2xl border border-slate-200 bg-white shadow-sm";

function Navigation({mode}:{mode:Mode}) {
  const groups = mode === "admin" ? adminGroups : memberGroups;
  const path = mode === "admin" ? "/admin" : mode === "member" ? "/dashboard" : "/membership";
  return <aside className="hidden w-64 shrink-0 border-r border-slate-200 bg-white lg:flex lg:flex-col">
    <div className="flex items-center gap-3 border-b border-slate-100 px-5 py-6">
      <span className="grid h-11 w-11 shrink-0 place-items-center rounded-xl bg-blue-700 font-bold text-white">IT</span>
      <div><p className="text-sm font-bold text-slate-900">MAHSA IT CLUB</p><p className="text-xs text-slate-500">{mode === "admin" ? "Administration" : "Member workspace"}</p></div>
    </div>
    <nav aria-label="Dashboard navigation" className="flex-1 space-y-5 px-3 py-5">
      {groups.map(group=><div key={group.name}>
        <p className="mb-2 px-3 text-[10px] font-bold uppercase tracking-widest text-slate-500">{group.name}</p>
        <div className="space-y-1">{group.items.map(item=>{
          const Icon=item.icon;
          const active=item.href===path;
          const content=<><Icon size={17} aria-hidden="true"/><span>{item.label}</span></>;
          return item.href ? <Link key={item.label} href={item.href} aria-current={active?"page":undefined} className={`flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm ${active?"bg-blue-50 font-semibold text-blue-700":"text-slate-600 hover:bg-slate-100"}`}>{content}</Link> : <span key={item.label} title="Design preview only — not connected" aria-disabled="true" className="flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-slate-500">{content}</span>;
        })}</div>
      </div>)}
    </nav>
    <div className="flex items-center gap-3 border-t border-slate-100 p-4"><span className="grid h-10 w-10 place-items-center rounded-full bg-blue-100 text-blue-700"><UserRound size={19}/></span><div><p className="text-sm font-semibold">{mode === "admin" ? "Committee preview" : "Club member preview"}</p><p className="text-xs text-slate-500">Sample profile</p></div></div>
  </aside>;
}
function Shell({mode,children}:{mode:Mode;children:ReactNode}) {
  return <div className="min-h-screen bg-[#F4F7FB] text-[#10233F] lg:flex">
    <Navigation mode={mode}/>
    <div className="min-w-0 flex-1">
      <header className="border-b border-slate-200 bg-white px-4 py-4 sm:px-7">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-2 text-sm font-medium text-slate-600"><span className="font-bold text-blue-700 lg:hidden">MITC HUB</span><span>{mode === "admin" ? "Administration" : "Workspace"}</span><ChevronRight size={15}/><span className="text-slate-900">{mode === "membership" ? "Membership" : "Overview"}</span></div>
          <div className="flex items-center gap-3"><div className="hidden items-center gap-2 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 text-xs text-slate-500 xl:flex"><Search size={15}/>Search (preview)</div><Bell size={20} className="text-slate-500" aria-hidden="true"/><span className="grid h-8 w-8 place-items-center rounded-full bg-blue-100 text-xs font-bold text-blue-700">{mode === "admin" ? "A" : "M"}</span></div>
        </div>
      </header>
      <div className="flex flex-wrap items-center gap-2 border-b border-blue-100 bg-blue-50/70 px-4 py-2.5 sm:px-7">
        <span className="mr-1 text-xs font-semibold text-blue-800">UI preview:</span>
        {([{href:"/admin",label:"Admin dashboard",mode:"admin"},{href:"/dashboard",label:"Member dashboard",mode:"member"},{href:"/membership",label:"Membership cards",mode:"membership"},{href:"/",label:"AI Event Creator",mode:"announcement"}]).map(link=><Link key={link.href} href={link.href} aria-current={mode===link.mode?"page":undefined} className={`rounded-md px-2.5 py-1.5 text-xs font-semibold ${mode===link.mode?"bg-blue-700 text-white":"bg-white text-blue-800 hover:bg-blue-100"}`}>{link.label}</Link>)}
      </div>
      <main className="mx-auto max-w-[1500px] p-4 sm:p-7 lg:p-8">{children}<footer className="mt-8 border-t border-slate-200 pt-5 text-xs text-slate-500">MITC HUB · MAHSA University · Frontend demonstration only. All records and statistics are illustrative.</footer></main>
    </div>
  </div>;
}
function Stat({label,value,note,icon:Icon,tone="blue"}:{label:string;value:string;note:string;icon:LucideIcon;tone?:"blue"|"green"|"amber"}){
  const noteColor=tone==="green"?"text-emerald-700":tone==="amber"?"text-amber-700":"text-blue-700";
  return <article className={`${panel} p-4 sm:p-5`}><div className="flex items-center justify-between gap-2"><p className="text-sm font-medium text-slate-500">{label}</p><span className="grid h-9 w-9 shrink-0 place-items-center rounded-lg bg-blue-50 text-blue-700"><Icon size={18}/></span></div><p className="mt-3 text-3xl font-bold tracking-tight text-slate-900">{value}</p><p className={`mt-2 text-xs font-medium ${noteColor}`}>{note}</p></article>;
}
function Heading({title,subtitle,children}:{title:string;subtitle:string;children?:ReactNode}){return <div className="mb-6 flex flex-wrap items-center justify-between gap-4"><div><h1 className="text-3xl font-bold tracking-tight sm:text-4xl">{title}</h1><p className="mt-2 text-sm text-slate-600">{subtitle}</p></div>{children}</div>}
function SectionTitle({title,detail}:{title:string;detail?:string}){return <div className="mb-4 flex items-center justify-between gap-3"><h2 className="font-bold text-slate-900">{title}</h2>{detail&&<span className="text-xs text-slate-500">{detail}</span>}</div>}
function GrowthChart(){return <div className={`${panel} min-w-0 p-5`}><SectionTitle title="Membership growth" detail="Last 6 months"/><svg className="h-auto w-full" viewBox="0 0 600 240" role="img" aria-label="Illustrative membership growth from 75 in July to 248 in December">
  <defs><linearGradient id="mitc-growth" x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#2563eb" stopOpacity="0.20"/><stop offset="100%" stopColor="#2563eb" stopOpacity="0.025"/></linearGradient></defs>
  {[250,200,150,100,50].map((v,i)=><g key={v}><line x1="48" y1={25+i*42} x2="580" y2={25+i*42} stroke="#e2e8f0" strokeDasharray="4 4"/><text x="38" y={29+i*42} textAnchor="end" fontSize="11" fill="#64748b">{v}</text></g>)}
  <path d="M48 172 L154 140 L260 113 L366 88 L472 61 L580 27 L580 193 L48 193 Z" fill="url(#mitc-growth)"/><path d="M48 172 L154 140 L260 113 L366 88 L472 61 L580 27" stroke="#2563eb" strokeWidth="3" strokeLinejoin="round" strokeLinecap="round" fill="none"/>
  {[[48,172],[154,140],[260,113],[366,88],[472,61],[580,27]].map(([x,y])=><circle key={x} cx={x} cy={y} r="4" fill="#fff" stroke="#2563eb" strokeWidth="2"/>)}
  {["Jul","Aug","Sep","Oct","Nov","Dec"].map((m,i)=><text key={m} x={48+i*106.4} y="221" textAnchor="middle" fontSize="12" fill="#64748b">{m}</text>)}
</svg></div>}

export function AdminPreview(){return <Shell mode="admin">
  <Heading title="Club overview" subtitle="Monitor your club’s performance and operations."><Link href="/" className="inline-flex items-center gap-2 rounded-xl bg-blue-700 px-4 py-3 text-sm font-semibold text-white hover:bg-blue-800"><Sparkles size={17}/>Create announcement</Link></Heading>
  <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><Stat label="Total members" value="248" note="+18 this month" icon={Users} tone="green"/><Stat label="Pending applications" value="12" note="Requires review" icon={ListChecks} tone="amber"/><Stat label="Upcoming events" value="06" note="3 this week" icon={CalendarDays}/><Stat label="Attendance rate" value="82%" note="+5% this semester" icon={ClipboardCheck} tone="green"/></div>
  <div className="mt-5 grid gap-5 xl:grid-cols-[1.65fr_1fr]"><GrowthChart/><section className={`${panel} p-5`}><SectionTitle title="Action required" detail="Sample queue"/><div className="space-y-3">{[{n:"12",t:"Membership applications",d:"Review applications",color:"bg-amber-50 text-amber-700"},{n:"03",t:"Project proposals",d:"Review proposals",color:"bg-blue-50 text-blue-700"},{n:"08",t:"Certificates pending",d:"Approve issuance",color:"bg-violet-50 text-violet-700"}].map(a=><div key={a.t} className="flex items-center gap-3 rounded-xl border border-slate-100 p-3"><span className={`grid h-11 w-11 shrink-0 place-items-center rounded-lg text-lg font-bold ${a.color}`}>{a.n}</span><div><p className="text-sm font-semibold">{a.t}</p><p className="mt-1 text-xs text-slate-500">{a.d}</p></div></div>)}</div></section></div>
  <div className="mt-5 grid gap-5 xl:grid-cols-[1.65fr_1fr]">
    <section className={`${panel} min-w-0 p-5`}><SectionTitle title="Upcoming events" detail="December 2026"/><div className="overflow-x-auto"><table className="w-full min-w-[400px] text-left text-sm"><thead className="bg-slate-50 text-xs uppercase text-slate-500"><tr><th scope="col" className="rounded-l-lg px-3 py-3 font-semibold">Event name</th><th scope="col" className="px-3 py-3 font-semibold">Registered</th><th scope="col" className="rounded-r-lg px-3 py-3 font-semibold">Status</th></tr></thead><tbody>{events.map(e=><tr key={e.title} className="border-b border-slate-100 last:border-0"><td className="px-3 py-4 font-medium">{e.title}<span className="mt-1 block text-xs font-normal text-slate-500">{e.date} · {e.venue}</span></td><td className="px-3 py-4 tabular-nums text-slate-600">{e.registered} / {e.capacity}</td><td className="px-3 py-4"><span className={`rounded-full px-2.5 py-1 text-xs font-semibold ${e.status==="Full"?"bg-amber-50 text-amber-800":"bg-emerald-50 text-emerald-700"}`}>{e.status}</span></td></tr>)}</tbody></table></div></section>
    <section className={`${panel} p-5`}><SectionTitle title="Recent activity"/>{[{title:"New member application",time:"5 minutes ago",c:"bg-blue-500"},{title:"Workshop registration opened",time:"25 minutes ago",c:"bg-emerald-500"},{title:"Certificates issued",time:"2 hours ago",c:"bg-violet-500"},{title:"Announcement published",time:"3 hours ago",c:"bg-amber-500"}].map(a=><div key={a.title} className="flex gap-3 border-b border-slate-100 py-3 last:border-0"><span className={`mt-1.5 h-2.5 w-2.5 shrink-0 rounded-full ${a.c}`}/><div><p className="text-sm font-medium">{a.title}</p><p className="mt-1 text-xs text-slate-500">{a.time}</p></div></div>)}</section>
  </div>
</Shell>}

export function MemberPreview(){return <Shell mode="member">
  <Heading title="Welcome back, Member!" subtitle="Here’s what’s happening in your tech community."><Link href="/membership" className="inline-flex items-center gap-2 rounded-xl border border-blue-200 bg-white px-4 py-3 text-sm font-semibold text-blue-700 hover:bg-blue-50"><QrCode size={18}/>My membership pass</Link></Heading>
  <section className="relative overflow-hidden rounded-2xl border border-blue-100 bg-linear-to-r from-blue-50 to-indigo-100 p-6 sm:p-8"><div className="relative z-10 max-w-xl"><p className="text-xs font-bold tracking-widest text-blue-700">FEATURED EVENT</p><h2 className="mt-2 text-2xl font-bold text-slate-900 sm:text-3xl">Build Your First Full-Stack App</h2><p className="mt-2 text-sm text-slate-600">Hands-on workshop · Open for registration</p><span title="Backend integration pending" className="mt-5 inline-flex items-center gap-2 rounded-lg border border-blue-200 bg-white px-4 py-2.5 text-sm font-semibold text-blue-700">Registration preview<ArrowRight size={16}/></span></div><Code2 className="absolute right-7 top-1/2 hidden -translate-y-1/2 text-blue-300 sm:block" size={110} strokeWidth={1.2}/></section>
  <div className="mt-5 grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><Stat label="Events attended" value="08" note="This semester" icon={CalendarDays}/><Stat label="Contribution XP" value="1,250" note="Sample activity points" icon={Trophy}/><Stat label="Active projects" value="02" note="1 task pending" icon={FolderKanban} tone="amber"/><Stat label="Certificates" value="04" note="Sample achievements" icon={Award}/></div>
  <div className="mt-5 grid gap-5 xl:grid-cols-[1.65fr_1fr]"><section className={`${panel} p-5`}><SectionTitle title="Upcoming events" detail="December 2026"/>{events.map(e=><div key={e.title} className="flex items-center gap-4 border-b border-slate-100 py-4 last:border-0"><div className="w-14 shrink-0 rounded-xl bg-blue-50 px-2 py-2 text-center"><p className="text-xl font-bold text-blue-700">{e.date.split(" ")[0]}</p><p className="text-xs font-medium uppercase text-slate-500">Dec</p></div><div className="min-w-0 flex-1"><p className="text-sm font-semibold">{e.title}</p><p className="mt-1 text-xs text-slate-500">{e.venue} · {e.status}</p></div><ChevronRight size={17} className="shrink-0 text-slate-400"/></div>)}</section><div className="space-y-5"><section className={`${panel} p-5`}><SectionTitle title="My learning progress"/><p className="text-sm text-slate-700">Full-stack development</p><div className="mt-3 h-2.5 overflow-hidden rounded-full bg-slate-100"><div className="h-full w-[62%] rounded-full bg-blue-600"/></div><p className="mt-2 text-xs text-slate-500">62% completed · Sample progress</p></section><section className={`${panel} p-5`}><SectionTitle title="Announcements"/>{["Hackathon registration open","New learning resources added"].map((a,i)=><div key={a} className="flex gap-3 border-b border-slate-100 py-3 last:border-0"><span className={`mt-1.5 h-2 w-2 rounded-full ${i===0?"bg-blue-500":"bg-violet-500"}`}/><p className="text-sm text-slate-700">{a}</p></div>)}</section></div></div>
  <section className={`${panel} mt-5 flex flex-wrap items-center justify-between gap-4 p-5`}><div className="flex items-center gap-4"><div className="grid h-12 w-12 place-items-center rounded-xl bg-blue-50 text-blue-700"><ShieldCheck size={25}/></div><div><h2 className="font-bold">Your digital membership</h2><p className="mt-1 text-sm text-slate-500">Preview your member ID and QR pass.</p></div></div><Link href="/membership" className="inline-flex items-center gap-2 text-sm font-semibold text-blue-700 hover:underline">View pass<ArrowRight size={17}/></Link></section>
</Shell>}

const demoMember={name:"Sample Student",code:"MITC-DEMO-001",track:"Cybersecurity",level:"Intermediate",skills:["Networking","Python","Security"],programme:"Bachelor of Information Technology",year:"2026"};
function DemoQR({size=164}:{size?:number}){return <div className="shrink-0 rounded-xl border border-slate-200 bg-white p-1"><Image src="/mitc-demo-qr.svg" width={size} height={size} alt="Demo QR code encoding MITC-DEMO-001, not a real membership credential" unoptimized className="h-auto max-w-full"/></div>}
export function MembershipPreview(){return <Shell mode="membership"><Heading title="Digital membership" subtitle="Your club identity, designed for easy access and event check-in."><Link href="/dashboard" className="rounded-lg border border-slate-200 bg-white px-4 py-3 text-sm font-semibold text-blue-700 hover:bg-blue-50">Back to dashboard</Link></Heading>
  <div className="mb-6 flex items-start gap-3 rounded-xl border border-blue-200 bg-blue-50 p-4 text-sm text-blue-900"><QrCode size={20} className="shrink-0"/><p>Design preview only. The QR code contains a sample identifier, not a verified member credential. No login or attendance service is connected.</p></div>
  <div className="grid items-start gap-6 2xl:grid-cols-[1.4fr_1fr]"><section className={`${panel} p-4 sm:p-6`}><SectionTitle title="Digital QR membership pass" detail="Full-size design"/><div className="overflow-hidden rounded-2xl border border-blue-200 bg-white"><div className="bg-blue-700 px-5 py-5 text-white sm:px-7"><p className="text-xl font-bold tracking-tight sm:text-2xl">MAHSA IT CLUB HUB</p><p className="mt-1 text-xs font-semibold tracking-widest text-blue-100">DEMO MEMBER CREDENTIAL · 2026</p></div><div className="grid items-center gap-5 p-5 sm:grid-cols-[minmax(0,1fr)_auto] sm:p-7"><div className="space-y-5"><div><p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Member code</p><p className="mt-1 break-all font-mono text-2xl font-bold text-slate-900 sm:text-3xl">{demoMember.code}</p></div><div><p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Member name</p><p className="mt-1 text-2xl font-bold">{demoMember.name}</p></div><div><p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Primary track</p><p className="mt-1 font-semibold text-blue-700">{demoMember.track} · {demoMember.level}</p><p className="mt-3 text-sm text-slate-600">{demoMember.skills.join(" · ")}</p></div></div><div className="flex flex-col items-center gap-2"><DemoQR/><p className="font-mono text-xs text-slate-500">{demoMember.code}</p></div></div><div className="border-t border-slate-100 bg-slate-50 px-5 py-3 text-xs text-slate-500">QR encodes the demo member code only. Not valid for door check-in.</div></div></section>
  <section className={`${panel} p-4 sm:p-6`}><SectionTitle title="Compact member ID" detail="Mobile design"/><div className="overflow-hidden rounded-2xl border border-blue-200 bg-linear-to-br from-white via-blue-50 to-blue-100 p-5"><div className="flex items-start justify-between gap-2"><div><p className="text-lg font-bold tracking-tight text-blue-950">MAHSA IT CLUB</p><p className="mt-1 text-[10px] font-semibold tracking-widest text-blue-700">DIGITAL MEMBER ID</p></div><GraduationCap className="text-blue-700" size={28}/></div><div className="mt-6 flex flex-wrap items-center gap-3"><span className="grid h-14 w-14 shrink-0 place-items-center rounded-full border border-blue-200 bg-white text-blue-700"><UserRound size={30}/></span><div className="min-w-[120px] flex-1"><p className="font-bold text-slate-900">{demoMember.name}</p><p className="mt-1 text-xs text-slate-600">{demoMember.programme}</p><p className="mt-1 break-all font-mono text-xs text-blue-800">{demoMember.code}</p></div><DemoQR size={88}/></div><div className="mt-6 flex flex-wrap items-center justify-between gap-3 border-t border-blue-200 pt-4"><div><p className="text-[10px] uppercase text-slate-500">Membership type</p><p className="text-sm font-semibold">General Member</p></div><div><p className="text-[10px] uppercase text-slate-500">Member since</p><p className="text-sm font-semibold">{demoMember.year}</p></div><span className="inline-flex items-center gap-1.5 rounded-full border border-blue-200 bg-white px-2.5 py-1 text-xs font-semibold text-blue-800"><CheckCircle2 size={13}/>Demo</span></div></div></section></div>
  <div className={`${panel} mt-5 p-5`}><SectionTitle title="Member information"/><dl className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{[{l:"Full name",v:demoMember.name},{l:"Member ID",v:demoMember.code},{l:"Programme",v:demoMember.programme},{l:"Primary track",v:demoMember.track},{l:"Experience",v:demoMember.level},{l:"Skills",v:demoMember.skills.join(", ")}].map(x=><div key={x.l} className="rounded-lg bg-slate-50 p-3"><dt className="text-xs font-medium text-slate-500">{x.l}</dt><dd className="mt-1 text-sm font-semibold">{x.v}</dd></div>)}</dl></div>
</Shell>}
