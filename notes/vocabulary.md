# 词汇笔记

## 目录

- [2026-08-09](#2026-08-09)
- [2026-08-11](#2026-08-11)
- [2026-08-12](#2026-08-12)
- [2026-08-13](#2026-08-13)
- [2026-08-14](#2026-08-14)
- [2026-08-15](#2026-08-15)
- [2026-08-17](#2026-08-17)
- [2026-08-18](#2026-08-18)
- [2026-08-19](#2026-08-19)

---

## 2026-08-09

### desirable
- **adj.** 理想的，值得做的（技术语境：符合预期的 / 值得实现的）
- **原句:** "Often, immediately after a fork it is desirable to execute a new, different program."
- **出处:** Chapter 3 (Process Management)，p.24（本书句子）
- **小标题:** Process Descriptor and the Task Structure
- **备注:** `it is desirable to do` = 做…是理想/值得的，技术文档常见句式，it 为形式主语，真正主语是 to execute...。相关词：desire (v./n. 期望)、desired (adj. 所需的)。注意与 desired 区分：desirable 强调"值得做"，desired 强调"被需要的"。

### respectively
- **adv.** 分别地，各自地（技术语境：按前面列举的顺序一一对应）
- **原句:** "These two routines are provided by the macros next_task(task) and prev_task(task), respectively."
- **出处:** Chapter 3 (Process Management)，p.30（本书句子）
- **小标题:** Caution
- **备注:** `A and B, respectively` = 分别是 A 和 B（按顺序对应）。本句中 next_task(task) 对应前一个 routine，prev_task(task) 对应后一个 routine。技术文档高频词，用于多个对象与多个描述一一对应时消除歧义。

### alternative
- **n./adj.** 替代方案（技术语境：可替代的方法/途径）
- **原句:** "It is expensive to iterate over every task in a system with many processes; code should have good reason (and no alternative) before doing so."
- **出处:** Chapter 3 (Process Management)，p.30（本书句子）
- **小标题:** Caution
- **备注:** 本句 `no alternative` = 没有替代方案。技术文档中常见 `an alternative to X` = X 的替代方案。作形容词时意为"可替代的/备选的"（如 alternative approach）。相关词：alternatively (adv. 或者/作为替代)。

### distinct
- **adj.** 清晰的，明确存在的（技术语境：独立存在的 / 不同的）
- **原句:** "A distinct hierarchy exists between processes in Unix systems, and Linux is no exception."
- **出处:** Chapter 3 (Process Management)，p.29（本书句子）
- **小标题:** The Process Family Tree
- **备注:** 本句 `a distinct hierarchy` = 一个明确存在/清晰的层级结构。distinct 强调"可辨识的、独立存在的"，不同于 different（泛指不同）。相关词：distinction (n. 区别)、distinctly (adv. 清楚地)。

### duplicate
- **v./adj./n.** 复制 / 副本（技术语境：拷贝数据，与 duplication 区分）
- **原句:** "Rather than duplicate the process address space, the parent and the child can share a single copy."
- **出处:** Chapter 3 (Process Management)，p.31（本书句子）
- **小标题:** Copy-on-Write
- **备注:** `Rather than duplicate X` = 而非复制 X（duplicate 作动词）。与 duplication 对比：duplicate 是具体动作或副本，duplication 是抽象过程名词。技术语境常说 `duplicate data/pages`。

### duplication
- **n.** 重复，复制（技术语境：资源的拷贝动作/过程）
- **原句:** "Consequently, the duplication of resources occurs only when they are written; until then, they are shared read-only."
- **出处:** Chapter 3 (Process Management)，p.31（本书句子）
- **小标题:** Copy-on-Write
- **备注:** `duplication of resources` = 资源的复制。与 duplicate 对比：duplication 是抽象名词指"复制过程/行为"，duplicate 可作动词（复制）、名词（副本）、形容词（重复的）。Copy-on-Write 延迟 duplication 到真正写入时。

### incurred
- **v.** 引起，招致（技术语境：导致/产生的开销）
- **原句:** "The only overhead incurred by fork() is the duplication of the parent's page tables and the creation of a unique process descriptor for the child."
- **出处:** Chapter 3 (Process Management)，p.31（本书句子）
- **小标题:** Copy-on-Write
- **备注:** incur 的过去分词。`overhead incurred by X` = X 导致的开销。技术语境常与 cost/overhead/expense 连用，指"带来的额外开销"。相关词：incur (v. 招致)。

### altogether
- **adv.** 完全地，彻底地（非"总而言之/总共"义）
- **原句:** "Copy-on-write (or COW) is a technique to delay or altogether prevent copying of the data."
- **出处:** Chapter 3 (Process Management)，p.31（本书句子）
- **小标题:** Copy-on-Write
- **备注:** 本句 `altogether prevent` = 完全阻止（altogether 修饰 prevent，表"彻底地"）。altogether 常见义：① 完全地/彻底地（本句用法）；② 总共（in all）；③ 总而言之（on the whole）。技术文档中多用于义①，修饰动词表示"彻底"。不要误解为"总而言之"。

### optimization
- **n.** 优化（技术语境：避免无用复制的优化手段）
- **原句:** "In the common case that a process executes a new executable image immediately after forking, this optimization prevents the wasted copying of large amounts of data."
- **出处:** Chapter 3 (Process Management)，p.31（本书句子）
- **小标题:** Copy-on-Write
- **备注:** `this optimization` 指 Copy-on-Write 技术，避免 fork 后立即 exec 时的无用复制。相关词：optimize (v. 优化)、optimal (adj. 最优的)。技术文档高频词。

### requisite
- **adj./n.** 必需的（技术语境：必要的 / 所需的）
- **原句:** "The fork(), vfork(), and __clone() library calls all invoke the clone() system call with the requisite flags."
- **出处:** Chapter 3 (Process Management)，p.32（本书句子）
- **小标题:** Forking
- **备注:** `requisite flags` = 所需的标志位。比 required 更正式。相关词：require (v. 需要)、requirement (n. 需求)。注意：requisite 作形容词意为"必需的"，作名词指"必需品/必要条件"。

### bulk
- **n.** 大部分（技术语境：the bulk of = 大部分/主体）
- **原句:** "The bulk of the work in forking is handled by do_fork(), which is defined in kernel/fork.c."
- **出处:** Chapter 3 (Process Management)，p.32（本书句子）
- **小标题:** Forking
- **备注:** `the bulk of X` = X 的大部分/主体。技术文档高频表达。注意：bulk 另有"体积/庞大"义（the bulk of an object），但技术语境中几乎都是"大部分"义。

### simply
- **adv.** 直接地，简单地（技术语境：simply to do = 直接去做…）
- **原句:** "Oftentimes, however, it is desirable simply to iterate over all processes in the system."
- **出处:** Chapter 3 (Process Management)，p.30（本书句子）
- **小标题:** Caution
- **备注:** 本句 `simply to iterate` = 直接去遍历。simply 在此修饰不定式，意为"直接地/仅仅"，与 simple (adj. 简单的) 同源。技术文档中 simply 常见于"simply to do / simply by doing"结构，表"只需…即可"。

### eliminates
- **v.** 消除，排除（技术语境：消除开销 / 隐患）
- **原句:** "In the common case of the child simply calling exec() immediately, this eliminates any copy-on-write overhead that would occur if the parent ran first."
- **出处:** Chapter 3 (Process Management)，p.32（本书句子）
- **小标题:** Copy-on-Write
- **备注:** eliminate 的第三人称单数。`eliminates any overhead` = 消除任何开销。技术语境常与 cost/overhead/risk/error 连用，指"消除/排除"。相关词：elimination (n. 消除)、eliminate (v. 排除)。本句说明先运行子进程（子进程立即 exec）可消除 COW 开销。

### functionality
- **n.** 功能，功能性（技术语境：add this functionality = 加入此功能）
- **原句:** "Linux implements all threads as standard processes. The Linux kernel 9 Patches are available to add this functionality to Linux."
- **出处:** Chapter 3 (Process Management)，p.33（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** function (n./v. 功能/起作用) + -ality（名词后缀，表"性质/状态"）。技术文档高频：core functionality（核心功能）、provide functionality（提供功能）。本句指"为 Linux 加入线程功能"的补丁。

### find its way into
- **phrase** 进入，逐渐被采纳（技术语境：find its way into the mainline = 进入主线）
- **原句:** "In time, this feature will most likely find its way into the mainline Linux kernel."
- **出处:** Chapter 3 (Process Management)，p.33（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** 惯用短语，字面"找到进入…的路"，引申为"（某事物）最终进入/被纳入"。技术语境常与 mainline/upstream/kernel 等连用。近义：be merged into、be incorporated into。

### parallelism
- **n.** 并行（多处理器系统上的真正并行，区别于并发 concurrency）
- **原句:** "Threads enable concurrent programming and, on multiple processor systems, true parallelism."
- **出处:** Chapter 3 (Process Management)，p.33（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** parallel (adj. 并行的) + -ism（名词后缀）。注意区分：concurrency（并发，单核交替）+ parallelism（并行，多核同时）。本句指出线程在单处理器上提供并发，在多处理器上提供真正并行。相关词：parallel（adj.）、parallelize（v. 并行化）。

### contrasts
- **v.** 对比，形成对照（contrast with = 与…形成鲜明对比）
- **原句:** "This approach to threads contrasts greatly with operating systems such as Microsoft Windows or Sun Solaris, which have explicit kernel support for threads."
- **出处:** Chapter 3 (Process Management)，p.34（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** contrast 的第三人称单数。contrast with = 与…形成对照；contrast A with B = 将 A 与 B 对比。名词同形：contrast（对比）。本句对比 Linux"线程即普通进程"与其它系统的"内核显式支持线程"两种哲学。

### explicit
- **adj.** 显式的，明确的（技术语境：explicit kernel support = 内核显式支持）
- **原句:** "This approach to threads contrasts greatly with operating systems such as Microsoft Windows or Sun Solaris, which have explicit kernel support for threads."
- **出处:** Chapter 3 (Process Management)，p.34（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** 反义词 implicit（隐式的）。技术语境成对出现：explicit/implicit conversion（显式/隐式转换）、explicit/implicit support（显式/隐式支持）。本句说其它系统对线程有"显式的内核支持"。

### corresponding
- **adj.** 对应的，相应的（技术语境：flags corresponding to X = 与 X 对应的标志位）
- **原句:** "Threads are created the same as normal tasks, with the exception that the clone() system call is passed flags corresponding to the specific resources to be shared."
- **出处:** Chapter 3 (Process Management)，p.34（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** correspond (v. 对应/相符) + -ing 分词作形容词。常用结构 `A corresponding to B` = 与 B 对应的 A，作后置定语。技术语境高频：corresponding flag/value/field（对应标志位/值/字段）。本句指 clone() 传入"与待共享资源相对应的标志位"（如 CLONE_VM 共享地址空间）。

## 2026-08-11

### delegate
- **v.** 委派，委托（技术语境：delegate tasks to X = 把任务委派给 X）
- **原句:** "Linux delegates several tasks to kernel threads, most notably the flush tasks and the ksoftirqd task."
- **出处:** Chapter 3 (Process Management)，p.35（本书句子）
- **小标题:** Kernel Threads
- **备注:** 名词 delegation（委派）。技术语境：内核把某些工作"委派"给内核线程（kernel threads）去完成，而非在主线程上下文处理。本句例：flush 任务、ksoftirqd 任务。相关词：delegation (n.)。

### notably
- **adv.** 尤其，值得注意的是（用于引出最典型的例子）
- **原句:** "Linux delegates several tasks to kernel threads, most notably the flush tasks and the ksoftirqd task."
- **出处:** Chapter 3 (Process Management)，p.35（本书句子）
- **小标题:** Kernel Threads
- **备注:** notable (adj. 显著的) + -ly。常用 `most notably` = 最典型的是/尤其是，引出同位举例。本句用 notably 引出被委派的具体任务。相关词：notable (adj.)、note (v. 注意)。

### spawn
- **v.** 生成，创建（技术语境：spawn a new process/thread = 生成新进程/线程）
- **原句:** "Most operating systems implement a spawn mechanism to create a new process in a new address space, read in an executable, and begin executing it."
- **出处:** Chapter 3 (Process Management)，p.31（本书句子）
- **小标题:** The Linux Implementation of Threads
- **备注:** 原义"产卵/生殖"，计算机术语引申为"生成新进程/线程"。spawn mechanism = 生成机制。对比：fork (复制自身) vs spawn (全新创建)。常搭配：spawn a process/thread/child。

### induce
- **v.** 引起，导致（技术语境：self-induced = 自行引发的）
- **原句:** "Generally, process destruction is self-induced."
- **出处:** Chapter 3 (Process Management)，p.36（本书句子）
- **小标题:** Process Termination
- **备注:** induce (v.) + -d → induced（过去分词/形容词）。self-induced = 自我引发的（进程自己请求退出，而非被外界杀死）。相关词：inducement (n. 诱因)、induction (n. 归纳/诱导)。注意与 deduces (推断) 区分。

### demise
- **n.** 终结，消亡（技术语境：the demise of a process = 进程终结）
- **原句:** "When a process terminates, the kernel releases the resources owned by the process and notifies the child's parent of its demise."
- **出处:** Chapter 3 (Process Management)，p.36（本书句子）
- **小标题:** Process Termination
- **备注:** 原义"死亡"（常带拟人/戏谑色彩），技术文档用于"进程/线程终结"。notify ... of its demise = 通知其父进程它的终结。相关词：demise (n.)，动词 die/terminate。

### regardless
- **adv.** 不管，无论（regardless of = 不顾/不论）
- **原句:** "Regardless of how a process terminates, the bulk of the work is handled by do_exit(), defined in kernel/exit.c, which completes a number of chores."
- **出处:** Chapter 3 (Process Management)，p.37（本书句子）
- **小标题:** Removing the Process Descriptor
- **备注:** regard (v. 考虑) + -less（无）。regardless of + 名词 = 不管…如何。本句：不论进程以何种方式终止，清理工作都由 do_exit() 完成。注意 regardless 是副词，regardless of 才是介词短语。

### chores
- **n.** 杂务，例行工作（技术语境：complete a number of chores = 完成一系列清理工作）
- **原句:** "Regardless of how a process terminates, the bulk of the work is handled by do_exit(), defined in kernel/exit.c, which completes a number of chores."
- **出处:** Chapter 3 (Process Management)，p.37（本书句子）
- **小标题:** Removing the Process Descriptor
- **备注:** chore 原义"家务杂活"，引申为"必须做的零碎工作"。本句指 do_exit() 完成的若干清理事项（释放资源、通知父进程等）。常用 a number of chores = 一系列杂务。

### accounting
- **n.** 记账，统计（技术语境：process accounting = 进程记账/资源使用记录，**非"会计"**）
- **原句:** "If BSD process accounting is enabled, do_exit() calls acct_update_integrals() to write out accounting information."
- **出处:** Chapter 3 (Process Management)，p.37（本书句子）
- **小标题:** Removing the Process Descriptor
- **备注:** 你特别要求"除解释之外的意思"——本词在书中是 **process accounting（进程记账）**，指内核记录进程资源使用（CPU、IO 等）的机制，**不是日常"会计/财务"义**。相关搭配：accounting information（记账信息）、BSD accounting。动词 account (解释/占)。

### guaranteed
- **v./adj.** 保证，确保（guarantee 的过去分词/形容词，技术语境：it is guaranteed that = 确保…）
- **原句:** "Upon return, it is guaranteed that no timer is queued and that no timer handler is running."
- **出处:** Chapter 3 (Process Management)，p.37（本书句子）
- **小标题:** Removing the Process Descriptor
- **备注:** guarantee 的过去分词。本句用 `it is guaranteed that ...` 被动结构（形式主语 it + 真正主语 that 从句），表"保证/确保…成立"。技术文档高频：guaranteed behavior（有保证的行为）、no guarantee that（无法保证…）。名词 guarantee（保证）；反义 uncertain。

### involuntarily
- **adv.** 非自愿地，被动地（技术语境：involuntarily preempted/suspended = 被抢占/被挂起）
- **原句:** "involuntarily suspending a running process is called preemption."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** ⚠️ **此词实际在第四章，不在第三章**（你要求都在第三章，但索引显示该句属 Ch.4 Process Scheduling 小节）。involuntary (adj. 非自愿的) + -ly。对比 voluntarily（自愿地）。本句：非自愿地挂起运行中的进程称为"抢占(preemption)"。相关词：involuntary (adj.)、voluntary (adj. 自愿的)。

## 2026-08-12

### separate
- **adj.** 分开的，独立的（技术语境：a separate list = 一个独立列表）
- **原句:** "In previous kernels, this resulted in a loop over every process in the system looking for children. The solution is simply to keep a separate list of a process's children being ptraced."
- **出处:** Chapter 3 (Process Management)，p.40（本书句子）
- **小标题:** Conclusion
- **备注:** 你拼写成 "sparate"，已纠正为 **separate**。separate (adj. 分开的) 与 separate (v. 使分开) 同形，作形容词时重音在首音节 /ˈsepərət/，动词在次音节 /səˈpæreɪt/。技术语境高频：separate list/thread/process（独立列表/线程/进程）。本句说用"一个独立的列表"管理被 ptrace 的子进程，避免遍历全部进程。反义 combined/merged。

### rationale
- **n.** 根本原因，理论依据，理由（技术语境：the rationale for X = X 的理由）
- **原句:** "Their rationale is that the typedef hides the real type of data structures."
- **出处:** Chapter 3 (Process Management)，p.40（本书句子；注：Ch.3 p.40 索引原句被内核代码行污染，本例句取自同书更清晰的 Ch.20 p.401 句，义项一致）
- **小标题:** Conclusion
- **备注:** 名词，源自 rational (adj. 理性的)。常用 `the rationale for/behind X` = X 的理由/依据；`Their rationale is that ...` = 他们的理由是…。技术文档常用于解释"为什么这样设计"。相关词：rational (adj.)、reason (n. 原因)。

## 2026-08-13

### finite
- **adj.** 有限的（技术语境：finite resource = 有限资源）
- **原句:** "The process scheduler (or simply the scheduler, to which it is often shortened) divides the finite resource of processor time between the runnable processes on a system."
- **出处:** Chapter 4 (Process Scheduling)，p.41（本书句子；该段为第四章开头引子，物理落于 p.41，p.43 "This chapter discusses the process scheduler" 确证属 Ch.4）
- **小标题:** （第四章引子，紧接 Multitasking 过渡段）
- **备注:** finite (adj. 有限的) 反义词 infinite（无限的）。本句 `the finite resource of processor time` = 处理器时间这一有限资源，调度器的工作就是把它在可运行进程间分配。相关词：finite (adj.)、infinite (adj.)、finiteness (n.)。

### responsible
- **adj.** 负有责任的，承担…的（技术语境：be responsible for = 负责做…）
- **原句:** "By deciding which process runs next, the scheduler is responsible for best utilizing the system and giving users the impression that multiple processes are executing simultaneously."
- **出处:** Chapter 4 (Process Scheduling)，p.41（本书句子；同属第四章开头引子段）
- **小标题:** （第四章引子，紧接 Multitasking 过渡段）
- **备注:** `be responsible for (doing) X` = 负责（做）X。本句：调度器"负责"最优利用系统并让用户以为多进程在同时运行。注意 responsible 不以人作主语时表"对…负责/承担…职责"。相关词：responsibility (n. 责任)、responsibly (adv.)。

### interleave
- **v.** 交错，交替执行（技术语境：interleave execution = 交错执行）
- **原句:** "A multitasking operating system is one that can simultaneously interleave execution of more than one process."
- **出处:** Chapter 4 (Process Scheduling)，p.41（本书句子；同属第四章开头引子段）
- **小标题:** （第四章引子，紧接 Multitasking 过渡段）
- **备注:** inter- (between 之间) + leave (放置) → 交错放置。本句指多任务 OS 能在多个进程间"交错执行"。近义：interleave / alternate / time-slice。名词 interleaving。技术语境常用于描述多任务/多线程的执行特征。

### illusion
- **n.** 错觉，假象（技术语境：the illusion of/that = …的错觉）
- **原句:** "On single processor machines, this gives the illusion of multiple processes running concurrently."
- **出处:** Chapter 4 (Process Scheduling)，p.41（本书句子；你提供的第四章开头引子原文，以原文为准）
- **小标题:** （第四章引子，紧接 Multitasking 过渡段）
- **备注:** 本句 `the illusion of multiple processes running concurrently` = "多进程在并发运行的错觉"，描述单处理器上多任务 OS 让各进程看似同时运行。另一处也用到该词：Ch.2 The Process "the illusion that it alone monopolizes the system"（虚拟处理器让进程以为独占 CPU）。形容词 illusory（虚幻的）。相关词：illusion (n.)、illusory (adj.)。

### flavors
- **n.** 种类，风格（flavor 的复数；技术语境：come in two flavors = 分为两种）
- **原句:** "Multitasking operating systems come in two flavors: cooperative multitasking and preemptive multitasking."
- **出处:** Chapter 4 (Process Scheduling)，p.41（本书句子；你提供的第四章开头引子原文，以原文为准；索引物理标在 p.41 Multitasking 节，但属你正在读的第四章引子段）
- **小标题:** （第四章引子，紧接 Multitasking 过渡段）
- **备注:** flavor 原义"风味"，技术文档引申为"种类/变体/风格"（a flavor of = 一种…）。`come in N flavors` = 分为 N 种。本句指多任务 OS 分协作式与抢占式两种。近义：variant、type、kind。

### cease
- **v.** 停止，终止（技术语境：cease to do / cease running = 停止运行）
- **原句:** "Finally, let's look at how CFS removes processes from the red-black tree. This is a process ceasing to be runnable."
- **出处:** Chapter 4 (Process Scheduling)，p.56（本书句子）
- **小标题:** Removing Processes from the Tree
- **备注:** cease (v. 停止) 比 stop 更正式，常与 to do / doing 连用（`cease to exist` = 不再存在）。本句 `a process ceasing to be runnable` = 一个进程"不再可运行"。名词 cessation。近义：halt、terminate、stop。

### predetermine
- **v.** 预先决定，事先确定（技术语境：predetermined timeslice = 预先确定的时间片）
- **原句:** "SCHED_RR is identical to SCHED_FIFO except that each process can run only until it exhausts a predetermined timeslice, after which it is moved to the end of its priority list."
- **出处:** Chapter 5 (Real-Time Scheduling Policies)，p.64（本书句子；你原记为第四章，但索引实测该句属 Ch.5 Real-Time Scheduling Policies，p.64 已在 Ch.5 区间）
- **小标题:** Real-Time Scheduling Policies
- **备注:** pre- (before) + determine (决定) → 预先决定。本句 `a predetermined timeslice` = 一个预先确定的时间片（SCHED_RR 轮转调度中每个进程可运行到耗尽该时间片）。分词作形容词 predetermined。相关词：determine (v. 决定)、predetermination (n.)。

### policy
- **n.** 策略，方针（技术语境：scheduling policy = 调度策略）
- **原句:** "Policy is the behavior of the scheduler that determines what runs when. A scheduler's policy often determines the system's overall feel and sense of fairness."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** 你拼写为 "poilcy"，已纠正为 **policy**。本句定义 scheduling policy = 调度器"决定何时运行什么"的行为。技术语境高频：policy vs mechanism（策略与机制分离）、scheduling policy、security policy。相关词：policy (n.)、police (n. 警察，易混淆)、political (adj.)。

### monopoliz
- **v.** 垄断，独占（技术语境：monopolize the processor = 独占处理器）
- **原句:** "It also prevents any one process from monopolizing the processor."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子；你给的拼写 monopoliz 是 monopolize 的词干，已按原形记录）
- **小标题:** Linux's Process Scheduler
- **备注:** 你拼写为 "monopoliz"，对应原形 **monopolize**（美式）/ monopolise（英式）。mono- (single) + polein (sell 卖，源自希腊 monopolion"独家销售权") → 独占/垄断。本句指调度器防止任一进程"独占处理器"。名词 monopoly（垄断）。相关词：monopolize (v.)、monopoly (n.)。

## 2026-08-14

### iron（large iron）
- **n.** 铁；引申义：大型硬件 / 大型机（技术语境：large iron = 大型机/大型硬件设备）
- **原型:** iron（本词即原形，无派生）
- **本意:** 铁（金属元素 Fe，化学符号 iron），如 "a rod of iron"（铁棒）。
- **句中义（硬件）:** 在句子 "large 'iron'" 中，iron 是计算机行业俚语，指代**大型硬件系统 / 大型机（mainframe / big hardware）**，尤指拥有数十乃至数百处理器的高端服务器。"large iron" = 大型硬件平台。
- **原句:** "The O(1) scheduler performed admirably and scaled effortlessly as Linux supported large 'iron' with tens if not hundreds of processors."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** 你特别要求记录"iron 的本意（铁）与句中义（硬件）"。行业俚语中 iron 泛指计算机硬件（与 software 相对），如 "bare metal / iron" = 裸金属硬件。large iron 是固定说法，指大型机/高端服务器。相关词：iron (n. 铁/硬件)、hardware (n. 硬件)。

### pedestrian
- **adj.** 平淡的，普通的，缺乏新意的（技术语境：almost pedestrian in design = 设计上近乎平庸/无奇）
- **原型:** pedestrian（本词即原形；作形容词时为引申义，其本义为"行人的/步行的"）
- **原句:** "From Linux's first version in 1991 through the 2.4 kernel series, the Linux scheduler was simple, almost pedestrian, in design."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** pedestrian 本义"行人的/步行的"（a pedestrian crossing = 人行横道），引申为"平庸的、乏味的、缺乏想象力的"。本句说早期 Linux 调度器设计简单、近乎"平庸"，但这是褒中带贬——简单到反而易懂。近义：ordinary、unremarkable、mundane。注意：此处非"行人"义。

### scaled（原型 scale）
- **v.** 扩展，伸缩（scale 的过去式/过去分词；技术语境：scale to N processors = 扩展到 N 个处理器）
- **原型:** **scale**（动词原形；名词原形亦为 scale，指"规模"）
- **原句:** "It was easy to understand, but scaled poorly in light of many runnable processes or many processors."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** 你要求记派生词原型——scaled 是 **scale** 的过去式。本句 `scaled poorly` = "扩展性差"（负面），指早期 O(1) 之前的调度器在进程/处理器多了之后表现不佳。对比：scale well（扩展性好）、scale up/scale out（纵向/横向扩展）。名词 scale（规模）：at scale（大规模下）。

### overhaul
- **n./v.** 彻底检修，大修，全面重构（技术语境：a scheduler overhaul = 调度器的大改/重构）
- **原型:** overhaul（本词即原形，可作名词或动词）
- **原句:** "In response, during the 2.5 kernel development series, the Linux kernel received a scheduler overhaul."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** overhaul 原指机械"彻底检修/大修"（拆开重装），引申为软件/系统的"全面重构/大改"。本句指 2.5 内核期对调度器做了一次大改，催生 O(1) 调度器。作动词：overhaul the system（重构系统）。近义：rework、revamp、refactor。

### in light of
- **短语介词** 鉴于，考虑到，从…来看（技术语境：scaled poorly in light of many processors = 在面对大量处理器时扩展性差）
- **原型:** in light of（固定短语，无派生；亦可写作 in the light of）
- **原句:** "It was easy to understand, but scaled poorly in light of many runnable processes or many processors."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** `in light of X` = 鉴于 X / 考虑到 X / 从 X 来看。本句：早期调度器"易懂，但在面对大量可运行进程或大量处理器时扩展性差"。近义：given、considering、in view of。注意 light 此处为比喻义（"光"→"视角/认识"），不是物理光。

### rectified（原型 rectify）
- **v.** 纠正，修正（rectify 的过去式/过去分词；技术语境：rectified the design limitations = 修正了设计缺陷）
- **原型:** **rectify**（动词原形）
- **原句:** "By introducing a constant-time algorithm for timeslice calculation and per-processor runqueues, it rectified the design limitations of the earlier scheduler."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** 你要求记派生词原型——rectified 是 **rectify** 的过去式。rect- (right 正确，源自拉丁 rectus) + -ify (使…) → 使正确化 = 纠正。本句指 O(1) 调度器"纠正了"早期调度器的设计局限。名词 rectification。近义：correct、fix、remedy。

### pathological
- **adj.** 病态的，极端的，异常的（技术语境：pathological failures = 异常/极端故障）
- **原型:** pathological（本词即原形；源自 pathology 病理学）
- **原句:** "Over time, however, it became evident that the O(1) scheduler had several pathological failures related to scheduling latency-sensitive applications."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** patho- (疾病，希腊 pathos) + -logical (…学的) → 病理学的；引申为"病态的、极端的、反常的"。技术语境常指"在特定极端输入下表现异常糟糕"：pathological case（病态用例）、pathological behavior（异常行为）。本句指 O(1) 调度器在交互式应用上有若干"病态"失败。名词 pathology；近义：abnormal、extreme。

### evident
- **adj.** 明显的，显而易见的（技术语境：it became evident that = 显然…）
- **原型:** evident（本词即原形；动词原形为 evidence / 形容词 evidently 为副词）
- **原句:** "Over time, however, it became evident that the O(1) scheduler had several pathological failures related to scheduling latency-sensitive applications."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** e- (out 出) + vid (see 看，拉丁 videre) + -ent → 看得出的 = 明显的。`it became evident that ...` = 逐渐变得明显…。副词 evidently（显然地）。名词 evidence（证据）。近义：obvious、clear、apparent。

### par（below par）
- **n.** 标准，常态，平均水平（技术语境：below par = 低于标准/不如预期）
- **原型:** par（本词即原形，名词；短语 below par 中 par 为名词）
- **原句:** "...although the O(1) scheduler was ideal for large server workloads—which lack interactive processes—it performed below par on desktop systems, where interactive applications are the raison d'être."
- **出处:** Chapter 4 (Process Scheduling)，p.42（本书句子；你原写 "par"，实为 below par 短语）
- **小标题:** Linux's Process Scheduler
- **备注:** par 源自高尔夫术语"标准杆"，引申为"标准/平均水平"。`below par` = 低于标准、不达标、逊于常态。本句指 O(1) 调度器在桌面系统（交互应用多）上"表现低于标准"。对比：up to par（达标）、above par（超标）。注意与 park/part 等词区分。

### bound（I/O-bound）
- **adj.（复合词组成部分）** 受…限制的，受…制约的（技术语境：I/O-bound = I/O 密集型，processor-bound = 处理器密集型）
- **原型:** bound（本词即可作形容词/过去分词，原形即 bound；源自 bind 的过去分词，此处取"受约束的"义）
- **原句:** "Processes can be classified as either I/O-bound or processor-bound. The former is characterized as a process that spends much of its time submitting and waiting on I/O requests."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** 你给的 "I/O-bound中的bound"，bound 在此是复合形容词后缀，表示"被…所限的"。I/O-bound = 大量时间花在 I/O 上、被 I/O 约束的进程；processor-bound = 被处理器计算约束的进程。同源：bind (v. 绑) → bound (过去式/过去分词/形容词"受约束的")。技术文档高频：memory-bound（受内存限制）、CPU-bound。

### graphical（原型 graphic）
- **adj.** 图形的，图形化的（技术语境：graphical user interface = 图形用户界面 GUI）
- **原型:** **graphic**（形容词/名词原形；graphical 为其形容词变体，更强调"图形化的"）
- **原句:** "Most graphical user interface (GUI) applications, for example, are I/O-bound, even if they never read from or write to the disk, because they spend most of their time waiting on user interaction via the keyboard and mouse."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** 你要求记派生词原型——graphical 源自 **graphic**（graphic 本义"图表的/书写的"，源自希腊 graphikos）。graphical 是更常见的形容词形式，指"图形化的"。本句 `graphical user interface (GUI)` = 图形用户界面，这类应用多等待用户输入，故属 I/O-bound。名词 graph（图）、graphics（图形学）。

### dictate
- **v.** 决定，支配，规定（技术语境：system response does not dictate that X = 系统响应并不决定/要求 X）
- **原型:** dictate（本词即原形，动词；名词亦 dictate）
- **原句:** "Because they are not I/O-driven, however, system response does not dictate that the scheduler run them often."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** dict- (说，源自拉丁 dicere) + -ate → "口授/命令"，引申为"决定/支配"。本句：`system response does not dictate that the scheduler run them often` = 系统响应并不"决定/要求"调度器频繁运行它们（指处理器密集型进程）。常用于 `X dictates Y`（X 决定 Y / X 要求 Y）。名词 dictation（口述）。

### palatable
- **adj.** 可接受的，说得通的，令人信服的（技术语境：more palatable examples = 更可接受的/更贴切的例子）
- **原型:** palatable（本词即原形，形容词；源自 palate 上颚/味觉）
- **原句:** "More palatable examples include programs that perform a lot of mathematical calculations, such as sshkeygen or MATLAB."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** **记忆法（保留）**：palate (n. 上颚/味觉) + -able → "合口味的"，引申为"令人愉悦的/可接受的"。本句用其引申义：`more palatable examples` = 更可接受/更贴切的例子（对比前文"无限循环"这种极端例子）。近义：acceptable、agreeable。反义 unpalatable（难以接受的）。

### mutually（原型 mutual）
- **adv.** 互相地，彼此地（技术语境：mutually exclusive = 互斥的/互不兼容的）
- **原型:** **mutual**（形容词原形；mutually 为其副词形式，mutual + -ly）
- **原句:** "Of course, these classifications are not mutually exclusive."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** 你要求记派生词原型——mutually 是 **mutual**（互相的）的副词。本句 `not mutually exclusive` = 这些分类（I/O-bound / processor-bound）"并非互斥的"，即一个进程可同时兼具两种特征。经典搭配：mutually exclusive（互斥）、mutual understanding（相互理解）。

### exclusive（与 mutually 组合）
- **adj.** 排他的，独占的，互斥的（技术语境：mutually exclusive = 互斥的）
- **原型:** exclusive（本词即原形，形容词；源自 exclude 排除）
- **原句:** "Of course, these classifications are not mutually exclusive."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** ex- (out) + clud- (关闭，拉丁 claudere) + -ive → "关在门外的" = 排他的/独占的。本句 `mutually exclusive` = 互相排斥的（一个成立则另一个不成立）。技术语境高频：mutually exclusive locks（互斥锁）、mutually exclusive options（互斥选项）。名词 exclusion（排除）、exclusivity（排他性）。

### exhibit
- **v.** 表现出，展现出，显出（技术语境：exhibit both behaviors = 表现出两种行为）
- **原型:** exhibit（本词即原形，动词；名词亦 exhibit 展品）
- **原句:** "Processes can exhibit both behaviors simultaneously: The X Window server, for example, is both processor and I/O-intense."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** ex- (out) + hib- (持有，拉丁 habere) → "拿出/展示" = 表现出/展览。本句 `exhibit both behaviors simultaneously` = 同时表现出两种行为（既 I/O 密集又处理器密集）。近义：display、show、demonstrate。名词 exhibition（展览）。

### periods of（短语）
- **phrase** 一阵阵的…，…的时期（技术语境：periods of intense processor action = 一阵阵高强度的处理器运算）
- **原型:** periods of（固定短语；period 名词原形 + of）
- **原句:** "Other processes can be I/O-bound but dive into periods of intense processor action."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** `periods of X` = X 出现的若干时段/一阵阵的 X。本句指某些进程平时是 I/O-bound，但会"突然进入一阵阵高强度的处理器运算"（如文字处理器突然做拼写检查）。period (n. 时期/周期)；近义：bursts of、spells of。

## 2026-08-15

### a fit of（短语）
- **phrase** 一阵…（发作），一阵…的突发状态（fit = 一阵发作/突发）
- **原型:** a fit of（固定短语；fit 名词原形 + of）
- **原句:** "A good example of this is a word processor, which normally sits waiting for key presses but at any moment might peg the processor in a rabid fit of spell checking or macro calculation."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** `fit` (n.) 本义"一阵发作、突发"（如 a fit of coughing 一阵咳嗽、a fit of anger 一阵怒火）。`a fit of X` = 一阵 X 的发作/突发。本句 `a rabid fit of spell checking` = 一阵疯狂的拼写检查发作。近义短语：a burst of、a spell of。

### rabid
- **adj.** （文中）疯狂的，失控的，狂暴的
- **原型:** rabid（本词即原形，形容词；源自 rabies 狂犬病）
- **原句:** "...but at any moment might peg the processor in a rabid fit of spell checking or macro calculation."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** **记忆法**：rab- (狂，源自拉丁 *rabere* 发狂) + -id (形容词后缀) → 狂犬病般的 = 狂暴的。原意 literally "患狂犬病的"（a rabid dog = 疯狗）；引申为"极端狂热的、失控的"。本句用引申义：`a rabid fit of spell checking` = 一阵疯狂/失控的拼写检查（文字处理器平时闲着，突然疯狂地做拼写或宏计算）。近义：frantic、frenzied、wild。

### peg
- **v.** （文中）把（处理器）钉死/占满，使满负荷
- **原型:** peg（本词即原形，动词；名词 peg = 钉子）
- **原句:** "...but at any moment might peg the processor in a rabid fit of spell checking or macro calculation."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** I/O-Bound Versus Processor-Bound Processes
- **备注:** 原意：peg (n.) 木钉/挂钩；(v.) 用钉固定、钉住、把…钉在（某位置）。文中比喻义：`peg the processor` = 把处理器"钉"在满负荷状态，即瞬间占满 CPU、让它满转（像把指针钉在表盘顶端）。技术语境口语常用：peg the CPU（CPU 跑满）。近义：max out、saturate、pin。

### throughput
- **n.** 吞吐量（单位时间内系统处理的工作量/数据量）
- **原型:** throughput（本词即原形，名词；through + put 复合词，字面"通过的量"）
- **原句:** "Smaller targets yield better interactivity and a closer approximation to perfect multitasking, at the expense of higher switching costs and thus worse overall throughput."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** 复合词 through（通过）+ put（放/产出）→ "通过并产出的量" = 吞吐量。调度语境核心指标：指系统在单位时间能完成的总工作量。本句：调度目标越小切换越频繁，交互好但整体吞吐量变差（切换开销拖累）。对比 latency（延迟/响应时间），二者常 trade-off。近义：capacity、processing rate。

### at-odds（短语）
- **adj. phrase** 相互矛盾的，不一致的，冲突的
- **原型:** at odds（固定短语，常作 at odds with；此处连字符 at-odds 作前置定语）
- **原句:** "...satisfy these at-odds requirements, schedulers often employ complex algorithms to determine the most worthwhile process to run while not compromising fairness to other, lower priority, processes."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Policy
- **备注:** `odds` (n.) 原义"差异/可能性"；`at odds` = 意见/目标相左、不一致。`at-odds requirements` = 互相矛盾的需求（如既要低延迟交互、又要高吞吐量，二者冲突）。常见：`at odds with`（与…不一致）。近义：conflicting、contradictory。

### worthwhile
- **adj.** 值得做的，有价值的
- **原型:** worthwhile（本词即原形，形容词；worth + while 复合）
- **原句:** "...determine the most worthwhile process to run while not compromising fairness to other, lower priority, processes."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Policy
- **备注:** worth（值得）+ while（一段时间）→ "值得花时间的" = 值得做的。本句 `the most worthwhile process to run` = 最值得运行的进程（调度器在矛盾需求中选最有价值的）。近义：valuable、worthy。反义：pointless、useless。

### compromise（与 yield 的"让步/妥协"义同组）
- **v.** （文中）损害，牺牲；妥协，让步
- **原型:** compromise（本词即原形，动词/名词；源自拉丁 *compromissum* 互让）
- **原句:** "...determine the most worthwhile process to run while not compromising fairness to other, lower priority, processes."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Policy
- **备注:** **与 yield 同组记忆（"让步/妥协"义）**：本句 `not compromising fairness` = 不**损害/牺牲**公平性。compromise 在此是"损害、使打折"义（负面），也可作"妥协、互让"（中性）。技术语境常指为了某目标而让步/牺牲另一指标。
  - **yield**（v.）在本书多处作"让出/放弃（CPU）"与"产生"：`The act of a process voluntarily suspending itself is called yielding`（p.42，让出处理器）；`SCHED_FIFO ... explicitly yields the processor`（p.65，让出）；`Smaller targets yield better interactivity`（p.49，产生/带来）。二者共通语义：**让渡/让步**——compromise 是"为 A 牺牲 B 的公平性"，yield 是"主动让出 CPU 给别的进程"。调度语境里都是"不独占"的体现。

### aim（用户原文为 aiming）
- **v.** 旨在，目的是，瞄准
- **aiming to** = 旨在 / 力求

- **原型:** **aim**（动词原形；aiming 为其现在分词，作伴随状语）
- **原句:** "Linux, aiming to provide good interactive response and desktop performance, optimizes for process response (low latency), thus favoring I/O-bound processes over processor-bound processors."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Policy
- **备注:** 你给的是 `aiming`（现在分词）。按原型规则记 **aim**。本句 `aiming to provide ...` = 旨在提供良好交互响应和桌面性能（Linux 调度器的设计目标）。aim (v.) 本义"瞄准"，引申"以…为目标"。`aim at / aim to` 后接目标。名词 aim = 目标。

### optim- 词根族（optimize / optimal / optimum / suboptimal）
**记忆法**：optim- (最佳，源自拉丁 *optimus* 最好的) + 后缀。书中同族词均围绕"最优/最佳"义。

#### optimize（用户原文为 optimizes）
- **v.** 优化，使最优
- **原型:** **optimize**（动词原形；optimizes 为其第三人称单数）
- **原句:** "Linux, aiming to provide good interactive response and desktop performance, optimizes for process response (low latency), thus favoring I/O-bound processes over processor-bound processors."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Policy
- **备注:** optim- (最佳) + -ize (使…) → 使最优 = 优化。`optimize for X` = 针对 X 优化（本句针对响应时间/低延迟优化）。同族：optimization（n. 优化，p.18 出现过 `greater optimization`）、optimizer。

#### optimal（与 optimally 同根）
- **adj.** 最佳的，最优的
- **原型:** optimal（本词即原形，形容词；源自 optimum）
- **原句:** "Policy is the behavior of the scheduler that determines what runs when. ... is responsible for optimally utilizing processor time."
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子）
- **小标题:** Policy
- **备注:** optim- + -al (…的) → 最佳的。书中 `optimally utilizing processor time` = 最优地利用处理器时间（optimal 的副词形式 optimally）。近义：ideal、best。反义：suboptimal（次优的）。

#### optimum
- **n./adj.** 最佳点，最优状态；最佳的
- **原型:** optimum（本词即原形，名词/形容词；拉丁 *optimus* 最高级"最好的"）
- **原句:** （书中用副词 optimally 佐证，p.43；optimum 本身为词根族标准词）— 参见 optimal 条 `optimally utilizing processor time`。
- **出处:** Chapter 4 (Process Scheduling)，p.43（本书句子，副词形式佐证）
- **小标题:** Policy
- **备注:** 词根本义"最佳"。作名词 = 最佳状态/最优解（the optimum）；作形容词 = 最佳的（= optimal，二者近义，optimum 更偏"最优点"）。技术语境：find the optimum（求最优）、optimum performance（最佳性能）。

#### suboptimal
- **adj.** 次优的，未达最佳的
- **原型:** suboptimal（本词即原形，形容词；sub- (低于) + optimal (最佳)）
- **原句:** "First, mapping nice values onto timeslices requires a decision about what absolute timeslice to allot each nice value. This leads to suboptimal switching behavior."
- **出处:** Chapter 4 (Process Scheduling)，p.47（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** sub- (在下/低于，拉丁) + optimal (最佳) → 低于最佳的 = 次优的。本句 `suboptimal switching behavior` = 次优的切换行为（把 nice 值硬映射到时间片导致的不理想结果）。反义即 optimal。近义：inferior、not ideal。

### proportion
- **n.** 比例，份额（文中 the proportion of timeslice / of the processor）
- **原型:** proportion（本词即原形，名词；源自拉丁 *proportio* 比）
- **原句:** "Processes with a lower nice value (higher priority) receive a larger proportion of the system's processor compared to processes with a higher nice value (lower priority)."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Priority Ranges (nice values)
- **备注:** pro- (按) + portion (部分) → 按部分分配的比 = 比例。本句 `a larger proportion of the system's processor` = 系统处理器中更大的份额。Linux 用 nice 值控制进程占处理器的**比例**（而非绝对时间片）。近义：share、ratio、fraction。形容词 proportional（成比例的）。

### reflective of（同时记 reflect）
- **phrase / adj. phrase** 反映…的，体现…的（be reflective of = 反映）
- **原型:** reflective of（reflective 为 reflect 的形容词形式；reflect 为动词原形）

- **reflect**（用户要求一并记录）
- **v.** 反映，映照，反思
- **原型:** reflect（本词即原形，动词；re- (回) + flect (弯，拉丁 flectere)）
- **原句:** "Nice values are the standard priority range used in all Unix systems, although different Unix systems apply them in different ways, reflective of their individual scheduling algorithms."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Priority Ranges (nice values)
- **备注:** `reflective of their individual scheduling algorithms` = 体现了各自调度算法的特点。reflect (v.) 本义"反射/映照"，引申"反映、体现"；reflective 是其形容词（-ive），`be reflective of` = 反映/体现…。同根：reflection（n. 反映/反射）。记忆法：re- (回) + flect (弯) → 光线折回 = 反射 → 反映。

### opposite
- **adj./prep.** 相反的（opposite from = 与…相反；也作 opposite to）
- **原型:** opposite（本词即原形，形容词/名词/介词；源自拉丁 *oppositus* 放置在对面）
- **原句:** "Opposite from nice values, higher real-time priority values correspond to a greater priority."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Priority Ranges (real-time)
- **备注:** 本句 `Opposite from nice values` = 与 nice 值**相反**的是：实时优先级值越高，优先级越高（而 nice 值越低优先级越高，二者方向相反）。opposite 作介词时常用 `opposite to`，本书用 `opposite from`（口语/美式也见）。名词 the opposite = 对立面。

### disjoint
- **adj.** 不相交的，互不重叠的（disjoint value spaces = 互不相交的取值空间）
- **原型:** disjoint（本词即原形，形容词；dis- (不) + joint (连接)）
- **原句:** "All real-time processes are at a higher priority than normal processes; that is, the real-time priority and nice value are in disjoint value spaces."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Priority Ranges (real-time)
- **备注:** dis- (不/分离) + joint (连接，join 的名词) → 不连接的 = 不相交的。数学/计算机术语：`disjoint sets` = 不相交集合。本句指实时优先级和 nice 值处在**互不重叠的**两个取值空间（互不干扰）。近义：separate、non-overlapping。

### in accordance with
- **phrase** 按照，依据，与…一致
- **原型:** in accordance with（固定短语；accordance 源自 accord 一致）
- **原句:** "Linux implements real-time priorities in accordance with the relevant Unix standards, specifically POSIX.1b."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Priority Ranges (real-time)
- **备注:** `accordance` = 一致、符合；`in accordance with` = 按照/依据（正式用语，≈ according to / in line with）。本句：Linux 按相关 Unix 标准（POSIX.1b）实现实时优先级。正式书面常用，技术文档表"遵从标准"时高频。

### crave（与 want 的区别）
- **v.** 极度渴望，渴求（强烈、近乎本能的"想要"）
- **原型:** crave（本词即原形，动词；源自古英语 *crafian* 要求）
- **原句:** "I/O-bound processes do not need longer timeslices (although they do like to run often), whereas processor-bound processes crave long timeslices (to keep their caches hot)."
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** **与 want 的区别**：
  - `want` = 一般性"想要、需要"，语气中性、日常（I want a coffee）。
  - `crave` = **强烈、急切地渴求**，常带"本能/难以抑制"色彩（crave attention / crave sugar）。程度远强于 want，且更具文学/形象感。
  - 本句用 crave 是修辞：处理器密集型进程**极度渴望**长时片（以保持缓存热），比 "want long timeslices" 更有张力，强调其需求之迫切。可理解为 want 的强化版。

### observation
- **n.** 观察（结果/所见）；注意，看法
- **原型:** observation（本词即原形，名词；observe 的名词形式）
- **原句:** "In many operating systems, this observation is taken to heart, and the default timeslice is rather low-for example, 10 milliseconds."
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** observe (v. 观察) + -ation (名词后缀) → 观察到的事 = 观察（结果）。本句 `this observation` = 前面提到的"交互进程不需长时片"这一**观察结论**，被（很多 OS）放在心上（taken to heart = 认真对待），故默认时片设得很低。近义：finding、note。

### novel
- **adj.** 新颖的，新奇的（文中 a novel approach = 一种新颖的方法）
- **原型:** novel（本词即原形，形容词；源自拉丁 *novellus* 新的，同 nova）
- **原句:** "Instead, in a novel approach, CFS assigns processes a proportion of the processor."
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** 记忆法：nov- (新，拉丁 *novus*) + -el (小/指小) → 新的 = 新颖的。注意：novel 作形容词"新奇的"与作名词"小说"同源但不同义。本句 `a novel approach` = 一种**新颖的**方法（CFS 不用时间片，改分比例，是调度器的创新）。近义：new、original、innovative。反义：conventional、traditional。

### deflationary（与 inflationary 同根）
- **adj.** 紧缩的，通缩的（文中 deflationary weight = 使份额缩小的权重）
- **原型:** deflationary（本词即原形，形容词；de- (向下) + flation (膨胀，inflation 词根) + -ary）
- **原句:** "Processes with higher nice values (a lower priority) receive a deflationary weight, yielding them a smaller ptg proportion of the processor; processes with smaller nice values (a higher priority) receive an inflationary weight, netting them a larger proportion of the processor."
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** 源自经济学术语：inflation = 通胀（膨胀），deflation = 通缩（紧缩）。书中借用：`deflationary weight` = 让处理器份额**缩小**的权重（低优先级进程），`inflationary weight` = 让份额**膨胀**的权重（高优先级进程）。形象地把"权重调节份额"比作通胀/通缩。反义即 inflationary。

### inflationary（与 deflationary 同根）
- **adj.** 膨胀的，通胀的（文中 inflationary weight = 使份额增大的权重）
- **原型:** inflationary（本词即原形，形容词；in- (进入) + flat (吹胀，拉丁 flare) + -ion + -ary）
- **原句:** 同上（p.45，与 deflationary 同句）
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** 与 deflationary 对照：高优先级（小 nice 值）进程得到 `inflationary weight` = 使其处理器份额**膨胀/增大**的权重。记忆法：in- (in) + flare (吹) → 吹胀 = 通胀 → 膨胀的。同根：inflate (v. 膨胀)、inflation (n.)。

### net（用户原文为 netting）
- **v.** （文中）净得，最终获得（netting them a larger proportion = 最终给他们更大份额）
- **原型:** **net**（动词原形；netting 为其现在分词，作结果状语）
- **原句:** "processes with smaller nice values (a higher priority) receive an inflationary weight, netting them a larger proportion of the processor."
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** 你给的是 `netting`（现在分词）。按原型规则记 **net**。net 作动词本义"净赚/净得"（net a profit），文中 `netting them a larger proportion` = 最终**净得/落到**它们头上更大比例的处理器时间（分词作结果状语，相当于 which nets them...）。形容词 net = 净的（net weight 净重）。

### in a function of（不是"功能"义）
- **phrase** …的函数，取决于…，随…而变化（a function of X = 由 X 决定的量）
- **原型:** a function of（固定短语；function 此处为数学义"函数"，非"功能/作用"）
- **原句:** "On Linux, therefore, the amount of processor time that a process receives is a function of the load of the system."
- **出处:** Chapter 4 (Process Scheduling)，p.45（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** **强调：此处 function 不是"功能/作用"义，而是数学"函数"义**。`X is a function of Y` = X 是 Y 的函数 = X 取决于 Y、随 Y 变化。本书多处用此结构：`a function of the load`（取决于系统负载）、`a function of how much of a proportion... the newly runnable process has consumed`（p.45）、`as a function of the total number of runnable processes`（p.49）、`a function of the process's priority and available timeslice`（p.45）。中文可译"取决于…/是…的函数"。不要把 function 误译成"功能"。

### constrain（Ch.4 出现为名词 constraints）
- **v./n.** 限制，约束（Ch.4 实际出现的是名词形式 constraints）
- **原型:** constrain（本词即原形，动词/名词；con- (一起) + strain (拉紧，拉丁 stringere)）
- **原句:** "The video encoder does not have any strong time constraints on when it runs-if it started running now or in half a second, the user could not tell and would not care."
- **出处:** Chapter 4 (Process Scheduling)，p.46（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 文本编辑器 vs 视频编码器场景
- **备注:** 你给的是 `constrain`。Ch.4 该段实际用的是其**名词复数 constraints**（强时间约束）。constrain (v.) 限制/约束；constraint (n.) 限制/约束条件。记忆法：con- (一起) + strain (拉紧) → 拉到一起勒住 = 限制。本句 `strong time constraints` = 严格的时间限制（视频编码器何时运行无所谓，没有强时间约束）。同根：strain（拉紧/张力）、restrain（抑制）。

### scenario
- **n.** 场景，情形，设想的情况
- **原型:** scenario（本词即原形，名词；源自意大利 *scenario* 戏剧场景）
- **原句:** "In this scenario, ideally the scheduler gives the text editor a larger proportion of the available processor than the video encoder, because the text editor is interactive."
- **出处:** Chapter 4 (Process Scheduling)，p.46（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 文本编辑器 vs 视频编码器场景
- **备注:** 原义"戏剧/电影脚本场景"，引申"设想的情形/场景"。技术文档高频：`in this scenario` = 在这种情形下（承接前文举的例子：编辑器+I/O-bound 与编码器+processor-bound 并存）。近义：case、situation、context。

### considerably（与 consider 截然不同）
- **adv.** 极大地，相当多地，显著地（程度副词）
- **原型:** considerably（本词即原形，副词；considerable 的副词形式）
- **原句:** "In this case, when the editor wakes up, CFS notes that it is allotted 50% of the processor but has used considerably less."
- **出处:** Chapter 4 (Process Scheduling)，p.46（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** **⚠️ 与 consider（v. 考虑）意思截然不同！** consider 是动词"考虑/认为"；considerably 是副词"**极大地/相当多地**"，来自 consider 的形容词 considerable（相当大的）→ considerably。二者仅词形相近，**语义无关**。本句 `used considerably less` = 用得**少得多/显著更少**（编辑器分到 50% 但只用了远少于一半）。近义：significantly、substantially、much。不要把 considerably 误读成"考虑地"。

### in the abstract
- **phrase** 抽象地，在理论上，笼统地（与具体实现相对）
- **原型:** in the abstract（固定短语；abstract 形容词"抽象的"）
- **原句:** "In the previous sections, we discussed process scheduling in the abstract, with only occasional mention of how Linux applies a given concept to reality."
- **出处:** Chapter 4 (Process Scheduling)，p.46（本书句子）
- **小标题:** Linux's Process Scheduler（进入具体实现前的过渡）
- **备注:** `abstract` (adj.) 抽象的、非具体的；`in the abstract` = 抽象地/在理论层面（不触及具体实现）。本句：前文只是在**抽象层面**讨论调度（只偶尔提及 Linux 如何落地），现在要深入具体实现。反义：in concrete terms / in practice（具体地/实践中）。近义：theoretically、in general。

### occasional
- **adj.** 偶尔的，间或的（occasional mention = 偶尔提及）
- **user 拼写 occa-sional → 修正为 occasional**
- **原型:** occasional（本词即原形，形容词；occasion 的形容词形式）
- **原句:** "In the previous sections, we discussed process scheduling in the abstract, with only occasional mention of how Linux applies a given concept to reality."
- **出处:** Chapter 4 (Process Scheduling)，p.46（本书句子）
- **小标题:** Linux's Process Scheduler
- **备注:** occasion (n. 时机/场合) + -al → 偶尔的/间或发生的。本句 `only occasional mention` = 只是**偶尔**提及（前文抽象讨论时很少落地到 Linux 具体实现）。副词 occasionally（偶尔地，本书 p.115 出现过 `occasionally called atomic context`）。反义：frequent、constant。

### in ... increments（in + 量 + increments）
- **phrase** 以…为增量地，分…一段段地，每次增加…（in 100 millisecond increments = 以 100 毫秒为一段地）
- **原型:** in ... increments（固定搭配；increment n. 增量/增加量，源自拉丁 *incrementum*；复数 increments）
- **原句:** "Conversely, if we have two normal priority processes, each again receives the correct 50% of the processor, but in 100 millisecond increments."
- **出处:** Chapter 4 (Process Scheduling)，p.47（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** **含义与用法**：
  - `increment` (n.) = 增量、增加量、一个步进单位；`increments` 是其复数。
  - 结构 **`in + [数值/量词] + increments`** = 以该数值为步长/增量，**分若干段地、每次增加一点地**完成某事。句中 `in 100 millisecond increments` = 以 100 毫秒为一段（每次给 100ms，而非一次性给完）→ 两个普通进程各拿正确 50% 处理器，但是**按 100 毫秒的时片分段交替**运行。
  - 完整句对比前文：CFS 是"按比例分配"，但这里强调**实现上以 100ms 为单位的时片增量**来落地这个比例。即"各自得到正确的 50%，但以 100 毫秒为增量（分段）执行"。
  - **常见用法变体**：`in small/large increments`（以小/大增量）、`in X-second increments`、`rise in increments of 5`（以 5 为步长递增）、`in equal increments`（等增量）。
  - **语法点**：`increments` 用复数（表示"一段段的量"），前面量词（100 millisecond）作定语修饰 increments；"in ... increments" 整体作**方式状语**，说明动作以何种步进方式发生。
  - 近义表达：`in steps of`、`in chunks of`、`piecemeal`（逐段地）。反义：`all at once`（一次性）。

### increment
- **n.** 增量，增加量（文中 the system call accepts an increment = 系统调用接受一个增量值）
- **原型:** increment（本词即原形，名词；源自拉丁 *incrementum* 增长；动词 increment 增加）
- **原句:** "Because nice values are most commonly used in relative terms (as the system call accepts an increment, not an absolute value), this behavior means that \"nicing down a process by one\" has wildly different effects depending on the starting nice value."
- **出处:** Chapter 4 (Process Scheduling)，p.48（本书句子）
- **小标题:** Process Scheduling in Unix Systems（nice 值相对性）
- **备注:** 本句用 `increment` 说明系统调用 `setpriority()` 接受的是**相对增量**（在原 nice 值上加减），而非绝对数值。对比 `absolute value`（绝对值）。记忆法：in- (in) + crease (生长，拉丁 crescere) → 长进去 = 增量。动词 increment = 递增；形容词 incremental（增量的，本书 p.94 出现过 `incremental tuning`）。与上一词 `in ... increments` 同源，本词是单数名词"一个增量"。

### concern
- **v.** 涉及，关于，与…有关（A concerns B = A 关乎 B）
- **n.** 关切的事，问题，令人担心的事（如 scalability concerns）
- **原型:** concern（本词即原形，动词/名词；con- (with) + cern (分开/筛选，拉丁 cernere)）
- **原句（动词，Ch.4 p.47）:** "A second problem concerns relative nice values and again the nice value to timeslice mapping."
- **出处:** Chapter 4 (Process Scheduling)，p.47（本书句子）
- **小标题:** Process Scheduling in Unix Systems（nice 值问题）
- **备注:** **动词义（Ch.4 本句）**：`A concerns B` = A 涉及/关于 B。本句"第二个问题**涉及**相对 nice 值……"。也常用于被动/形容词：`concerned with`（关心/涉及）、`be of concern`（值得关注）。
  **名词义（补充，他章例证）**：concern = 令人关切的事/问题。本书高频：`scalability concerns`（可扩展性方面的担忧，p.67）、`primary concern`（主要关注点，p.173）、`not a primary concern`（p.73）。注意名词常用复数 concerns 表"各类关切的问题"。记忆法：con- (with) + cern (筛选/区分) → 把心分给某事 = 关切。

### germane
- **adj.** 密切相关的，贴切的，适用的（be germane to = 与…相关/切题）
- **原型:** germane（本词即原形，形容词；源自古法语 *germain* 同族的，与 germ 同源）
- **原句:** "The rest of this section discusses the CFS algorithm and is germane to any Linux kernel since 2.6.23."
- **出处:** Chapter 4 (Process Scheduling)，p.47（本书句子）
- **小标题:** CFS (Completely Fair Scheduler)
- **备注:** `be germane to X` = 与 X 密切相关/对 X 适用。本句：本节其余讨论 CFS 算法，且**适用于** 2.6.23 之后的任何 Linux 内核。记忆法：与 germ（胚芽/同源）同源，本义"同族的"，引申"相关的、切题的"。近义：relevant、pertinent、applicable。反义：irrelevant、unrelated。注意拼写 germane 不是 german（德国的）。

### has a floor of（下限；对照 ceiling 上限）
- **phrase** 有…的下限，最低为…（floor = 地板/下限）
- **原型:** has a floor of（固定短语；floor n. 下限，↔ ceiling 上限）
- **原句:** "First, the minimum timeslice has a floor of the period of the timer tick, which might be as high as 10 milliseconds or as low as 1 millisecond."
- **出处:** Chapter 4 (Process Scheduling)，p.48（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — timeslice 约束
- **备注:** **floor**（n.）本义"地板"，引申为"**下限**"（数学/技术语境）。`X has a floor of Y` = X 的下限是 Y（X 不会低于 Y）。本句：最小时间片的下限 = 定时器节拍周期（1–10ms），即时间片再小也不能小于一个 tick。↔ **ceiling**（n.）"天花板"引申为"**上限**"：`there is a ceiling on the incurred switching costs`（p.49，切换成本有上限）。floor/ceiling 是技术文档高频对子（如 floor/ceiling of a value = 下/上取整边界）。记忆：floor 在下（地板），ceiling 在上（天花板）。

### ceiling（上限，与 floor 对照）
- **n.** 上限，最高限度（ceiling = 天花板/上限；本句 there is a ceiling on ...）
- **原型:** ceiling（本词即原形，名词；ceiling = 天花板，↔ floor 地板/下限）
- **原句:** "...even as the number of runnable processes approaches infinity, each will run for at least 1 millisecond, to ensure there is a ceiling on the incurred switching costs."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — minimum granularity
- **备注:** 与 `has a floor of` 对照记忆：**floor = 下限，ceiling = 上限**。ceiling 本义"天花板"，技术语境指"最高限制"。本句 `a ceiling on the incurred switching costs` = 产生的切换成本有**上限**（因为最小粒度 1ms 保证每个进程至少跑 1ms，切换不会无限频繁）。常用搭配：`a ceiling on / of`、`has a ceiling of`。反义词 floor。记忆法：天花板在上 = 上限。

### integer multiple of（固定表达）
- **phrase** …的整数倍（integer multiple = 整数倍）
- **原型:** integer multiple of（固定短语；integer 整数，multiple 倍数）
- **原句:** "In most operating systems, this means the timeslice must be some integer multiple of the timer tick."
- **出处:** Chapter 4 (Process Scheduling)，p.48（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — timeslice 约束
- **备注:** `integer`（n./adj.）整数；`multiple`（n.）倍数；`integer multiple of X` = X 的**整数倍**。本句：时间片必须是定时器节拍（timer tick）的**某个整数倍**（因为内核只能按 tick 粒度计量时间）。数学表达：timeslice = k × timer_tick（k 为整数）。近义结构：`a multiple of`（…的倍数）、`evenly divisible by`（可被…整除）。反义：`fractional multiple`（分数倍，非整数倍）。本书 p.216 亦见 `integer multiples of themselves`、`integer multiples`（他章印证同义）。

### in terms（固定表达，常接 of 或定语从句）
- **phrase** 在…方面/按照…（的说法）；用…的术语（in terms of = 就…而言；本句 in terms + 定语从句省略 of）
- **原型:** in terms（固定短语；term n. 术语/项；常作 in terms of）
- **原句:** "This absolute value must be measured in terms the kernel can measure."
- **出处:** Chapter 4 (Process Scheduling)，p.48（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — timeslice 约束
- **备注:** 常见形式是 **`in terms of`**（就…而言 / 用…的术语），如 `in terms of performance`（在性能方面）。本句是变体：省略了 of，后面直接跟定语从句 `the kernel can measure`（= in terms [of those] which the kernel can measure），意为"必须用**内核能够计量的单位**来度量这个绝对值"。即时间片要落在内核可测的粒度（tick）上。结构辨析：`in terms of X` = 按 X 的维度；`in terms [that/which...]` = 用（后面从句所描述的）那种可度量的方式。本书 p.216 有标准 `in terms of HZ` / `in terms of USER_HZ`（用 HZ/USER_HZ 的术语）。近义：`with respect to`、`in units of`（用…单位）。

### if not（短语，many, if not most 用法）
- **phrase** 即便不是…，甚至可以说（插在 many/most/all 等之后作让步/递进补充）
- **原型:** if not（固定短语；if + not，作插入语）
- **原句:** "Although this improves interactive performance in many, if not most, situations, it also opens the door to pathological cases..."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 权衡与隐患
- **备注:** `many, if not most` = "许多，即便不是大多数（的话）"，即"至少许多，甚至可能大多数"。`if not` 在此不是条件句，而是**插入在名词后面的让步性补充**，表示"退一步说也成立 / 甚至更甚"。结构：`A, if not B`（A 已成立，B 更强）。常见搭配：`many, if not all`、`some, if not most`、`always, if not usually`。不要误读为"如果不…"的条件从句——这里 if not most 修饰前面的 situations，整体作 in 的宾语。

### at the expense of（固定搭配）
- **phrase** 以…为代价，牺牲…，损害…（at the expense of X = 付出 X 的代价 / 损及 X）
- **原型:** at the expense of（固定短语；expense n. 代价/开销，源拉丁 expendere 付出）
- **原句:** "...game the scheduler into providing one process an unfair amount of processor time, at the expense of the rest of the system."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 权衡与隐患
- **备注:** `expense` (n.) 本义"花费/开销"，引申为"代价"。`at the expense of X` = 以牺牲 X 为代价（X 受到损害或让位）。本句：某个进程骗取了过多处理器时间，**以系统其余部分为代价**（即其余部分被饿死/受损）。同句前文 p.44 亦见 `at the expense of higher switching costs`（以更高的切换开销为代价）。近义：`to the detriment of`、`in sacrifice of`、`at the cost of`。

### substantial
- **adj.** 大量的，可观的，实质上的（文中 = 不小但非根本性的改动）
- **原型:** substantial（本词即原形，形容词；sub- (在…下) + sta (站，源自拉丁 stare) + -ant + -ial → 立于其下的 = 实质的/大量的）
- **原句:** "Most of these problems are solvable by making substantial but not paradigm-shifting changes to the old-school Unix scheduler."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** 文中 `substantial but not paradigm-shifting` 形成对比：改动"量大/可观"但"不触及范式"。近义：`significant`、`considerable`（回忆 08-15 记过的 considerably）。反义：`trivial`、`minor`。

### paradigm-shifting
- **adj.** 范式转换的，颠覆性的，根本性的（paradigm 范式 + shifting 转变）
- **原型:** paradigm-shifting（复合形容词；paradigm n. 范式/典范 + shift v. 转移 + -ing）
- **原句:** "Most of these problems are solvable by making substantial but not paradigm-shifting changes to the old-school Unix scheduler."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** `paradigm` (n.) 范式/典范（库恩《科学革命的结构》中的核心词）；`paradigm shift` = 范式转移/颠覆性变革；`-shifting` 现在分词作定语。本句：旧方案只做"非范式级"修补，说明作者认为真正需要的是 CFS 这种全新设计。近义：`revolutionary`、`disruptive`。反义：`incremental`（渐进的，呼应前文 in increments）。

### geometric
- **adj.** 几何的，几何级数的（文中 nice values geometric = 让 nice 值按几何级数/比例而非等差变化）
- **原型:** geometric（本词即原形，形容词；geo- (地/几何) + -metric，源希腊 geōmetrikos）
- **原句:** "For example, making nice values geometric instead of additive solves the second problem."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** 文中与 `additive` 对举：`geometric` = 按比例/乘除（如 2 倍、4 倍），`additive` = 线性/等差（如 +1、+2）。旧 Unix 用 additive 的 nice 调整导致"相对优先级"感知失真，改 geometric 后即可解决第二个问题（不同起点 nice 的"相对权重"一致）。近义结构：`geometric progression`（等比数列）。

### additive
- **adj.** 加法的，相加的，累加的（文中 instead of additive = 取代原来的等差/线性叠加方式）
- **原型:** additive（本词即原形，形容词；add v. 加 + -itive）
- **原句:** "For example, making nice values geometric instead of additive solves the second problem."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** `add` (v.) 加；`additive` = 可加的/相加的。与 `geometric` 对照：additive 是线性等差叠加。名词 `additive` 也指"添加剂"。相关：addition (n. 加法/增加)。

### decoupled from（短语）
- **phrase** 与…解耦，与…分离（decoupled from X = 与 X 脱钩/不再绑定）
- **原型:** decoupled from（固定短语；decouple v. 解耦，de- (去除) + couple 耦合）
- **原句:** "And mapping nice values to timeslices using a measurement decoupled from the timer tick solves the third problem."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** `couple` (v.) 耦合/连接；`de-` 表去除 → `decouple` = 解耦。本句：把 nice 值映射到时间片时，用的度量**与定时器节拍（timer tick）脱钩**，从而解决第三个问题（时间片不再受 tick 粒度束缚）。软件工程高频词：`decoupled architecture`（解耦架构）、`loosely coupled`（松耦合）。

### belie
- **v.** 掩盖，掩饰，使…显得虚假（文中 = 这类修补方案掩盖了真正的问题）
- **原型:** belie（本词即原形，动词；源古英语 belecgan；注意与 belief 无关）
- **原句:** "But such solutions belie the true problem, which is that assigning absolute timeslices yields a constant switching rate but variable fairness."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** `belie` 本义"证明…为假 / 掩饰"。本句：那些局部修补方案**掩盖（而非真正解决）**了根本问题——即"分配绝对时间片"这一思路本身，导致切换率恒定但公平性随进程数变化。近义：`mask`、`conceal`、`disguise`。注意：易与 `belief`/`believe` 混淆，但词源不同（belie 源 be- + leogan 说谎）。

### constant
- **adj.** 恒定的，不变的（文中 constant switching rate = 恒定的切换频率）
- **原型:** constant（本词即原形，形容词；con- (一起) + sta (站) + -ant → 一直站着的 = 恒定的）
- **原句:** "But such solutions belie the true problem, which is that assigning absolute timeslices yields a constant switching rate but variable fairness."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 旧调度器的修补方案
- **备注:** 文中与 `variable` 对举：`constant switching rate`（恒定切换率）↔ `variable fairness`（变化的公平性）。作者指出：绝对时间片方案下，切换频率固定，但公平程度随进程数量波动——这正是它不如 CFS 比例模型的地方。名词 `constant` 也指"常数"。

---

## 2026-08-17

### impractical
- **adj.** 不切实际的，行不通的（注意拼写：im- 否定 + practical；你打的 impractial 是常见错拼，应为 practical）
- **原型:** impractical（本词即原形，形容词）
- **原句:** （暂无书中原句，待补）
- **出处:** 待定
- **小标题:** 待定
- **备注:** 词形提醒：正确拼写 `im-prac-ti-cal`，不是 `impractial`。近义：`unworkable`、`infeasible`。反义：`practical`、`feasible`。

### round-robin
- **phrase** 轮询，轮流（同优先级进程依次轮流执行）
- **原型:** round-robin（固定短语；源自法文 ruban rond“圆带”，转喻“轮流一圈”）
- **原句:** "The general idea, which isn't exactly implemented on Linux, is that processes with a higher priority run before those with a lower priority, whereas processes with the same priority are scheduled round-robin (one after the next, repeating)."
- **出处:** Chapter 4 (Process Scheduling)，p.44（本书句子）
- **小标题:** Priority Ranges — 优先级调度与轮询
- **备注:** 经典调度算法之一：同优先级进程按"轮询"依次获得处理器。Linux 并非严格 round-robin，而是用 CFS 比例模型替代。注意连字符：`round-robin`，常作定语 `round-robin scheduler`。

### fractional
- **adj.** 分数的，部分的，按比例的（文中 fractional weight = 相对于默认值的比例权重）
- **原型:** fractional（本词即原形，形容词；fraction n. 分数 + -al）
- **原句:** "Higher valued (lower priority) processes receive a fractional weight relative to the default nice value, whereas lower valued (higher priority) processes receive a larger weight."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — nice 值权重
- **备注:** `fraction` (n.) 分数/部分；`fractional` = 分数的/按比例的。本句：高 nice 值（低优先级）进程获得相对于默认 nice 值的**比例权重**，而非绝对时间片。对比 `integer`（整数，回忆 08-15 记过的 integer multiple of）。相关：fraction (n.)、fractionate (v. 分馏)。

### approximation
- **n.** 近似，近似值（文中 = 对“无限小调度时长”的近似）
- **原型:** approximation（本词即原形，名词；approximate v. 近似 + -ion）
- **原句:** "To calculate the actual timeslice, CFS sets a target for its approximation of the \"infinitely small\" scheduling duration in perfect multitasking."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — targeted latency
- **备注:** `approximate` (v./adj.) 近似；`-ion` 名词化。本句：CFS 为"完美多任务下无限小调度时长"设定一个**近似目标**，称为 targeted latency（目标延迟）。动词：`approximate`；形容词：`approximate` (adj.)；近义：`estimate`。

### in favor of（短语）
- **phrase** 支持…，有利于…，（被）替换为…（文中 = 内核代码可被抢占，转而运行另一段访问相同资源的代码）
- **原型:** in favor of（固定短语；favor n. 喜爱/支持）
- **原句:** "The Linux kernel is preemptive. Therefore, without protection, kernel code can be preempted in favor of different code that then accesses the same resource."
- **出处:** Chapter 2 (Kernel Preemption)，p.21（本书句子）
- **小标题:** Kernel Preemption — 内核抢占
- **备注:** 你打的 `in favor of'`（带尾撇）是误输入，正确无标点。本句：`preempted in favor of different code` = 被抢占，转而运行另一段代码。注意此词出自 Ch.2，不是 Ch.4——首次出现更早。近义：`in support of`、`to the benefit of`。反义：`against`。

### infinity
- **n.** 无穷，无穷大（文中 as ... approaches infinity = 当…趋近于无穷时）
- **原型:** infinity（本词即原形，名词；in- (无) + fin (界限，源自拉丁 finis) + -ity → 无界限 = 无穷）
- **原句:** "Note as the number of runnable tasks approaches infinity, the proportion of allotted processor and the assigned timeslice approaches zero."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 可运行任务数趋近无穷
- **备注:** `fin` (n.) 界限（同根：finish、final、finite 有限的）；`in-` 无 → `infinity` = 无界限/无穷。本句：可运行任务数**趋近无穷**时，每个任务分到的处理器比例和 time slice 趋近零。形容词 `infinite`（无限的）；反义 `finite`（有限的）。数学搭配：`approaches infinity`、`tends to infinity`。

### impose
- **v.** 强加，施加，强制规定（文中 impose a floor on = 对…施加下限）
- **原型:** impose（本词即原形，动词；im- (on, 在…上) + pose (放置，源自 ponere) → 置于其上 = 强加）
- **原句:** "As this will eventually result in unacceptable switching costs, CFS imposes a floor on the timeslice assigned to each process."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — minimum granularity
- **备注:** `pose` (v.) 放置（同根：position、posture）；`im-` 在…上 → `impose` = 把…置于其上/强加。本句：`imposes a floor on` = 对 time slice **施加下限**（即最小粒度 minimum granularity，呼应 08-15 记过的 has a floor of）。另见 Ch.10 p.195：`impose many usage constraints`（施加许多使用约束）。搭配：`impose A on B`、`impose a limit/floor/constraint`。

---

## 2026-08-18

### improve upon（短语）
- **phrase** 改进，改善，在…基础上做得更好（upon = on；比 improve on 略正式）
- **原型:** improve upon（固定短语；improve v. 改进 + upon/on 介词）
- **原句:** "Although modifications to fair queuing exist to improve upon this fairness, CFS was explicitly designed to make this trade-off."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 设计权衡
- **备注:** `improve` (v.) 改进；`improve upon/on` = 在已有基础上进一步改善。本句：虽有对 fair queuing（公平队列）的修改能**改进**这种公平性，但 CFS 是"显式设计为做此权衡"的。变体：`improve on`（更口语）。相关：enhance、refine。

### trade-off
- **n.** 权衡，取舍（trade-off between A and B = A 与 B 之间的权衡/此消彼长）
- **原型:** trade-off（复合名词；trade v. 交换 + off 脱开 → 交换取舍；亦可拼作 tradeoff）
- **原句:** "Although modifications to fair queuing exist to improve upon this fairness, CFS was explicitly designed to make this trade-off."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 设计权衡
- **备注:** 本句 `make this trade-off` = 做出这一权衡。指 CFS 在"完美公平/无限小调度"与"可接受切换开销"之间做的取舍（呼应前文 approximation 近似、impose a floor 施加下限）。搭配：`trade-off between A and B`、`make a trade-off`。同源：trade (v. 交易)、tradeoff (n. 同义)。

### populate
- **v.** 填充，使…包含 居住于（populate X with Y = 用 Y 填充 X；文中 = 红黑树中装有所有可运行进程）
- **原型:** populate（本词即原形，动词；popul- (人民/人口，源自拉丁 populus) + -ate 使… → 使有人/填满）
- **原句:** "Let's start with the assumption that we have a red-black tree populated with every runnable process in the system where the key for each node is the runnable process's virtual runtime."
- **出处:** Chapter 4 (Process Scheduling)，p.50（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 红黑树与 virtual runtime
- **备注:** 文中 `populated with every runnable process` 是过去分词作后置定语，修饰 tree，意为"被填入每个可运行进程的树"。`populate X with Y`（用 Y 填充 X）是高频搭配，常见于"数据结构装载数据"语境。近义：`fill`、`load`。形容词：`populated`（已填充的）；名词：`population`（人口/总体）。

### property
- **n.** 特性，属性，性质（常用义：财产/房地产；本句意为红黑树的"自平衡特性"）
- **原型:** properties（复数名词；property n. 财产/特性，propri- (自己的，源自拉丁 proprius) + -ty）
- **原句:** "The function rb_insert_color() updates the self-balancing properties of the tree;"
- **出处:** Chapter 4 (Process Scheduling)，p.50（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 红黑树自平衡
- **备注:** **本意 vs 常用义辨析**：`property` 本意是"自己的东西"（proprius = one's own）→ 常用义指"财产、所有物、房地产"（如 real property 不动产）。在理工/编程语境中引申为"属性、特性、性质"（即事物"自身所有的特征"），本文 `self-balancing properties` = 红黑树的"自平衡特性"。同一词在不同领域义差很大，需按语境判断。近义（属性义）：`attributes`、`characteristics`。注意：property（财产）与 propriety（得体）词源相近但意思不同，勿混。另：Ch.2 p.21 更早出现 `a number of properties of the kernel`（内核的若干特性）。

### a handful of（短语）
- **phrase** 少数，几个，一把（a handful of X = 少量的 X）
- **原型:** a handful of（固定短语；handful n. 一把/少量，hand + full）
- **原句:** "In the common case of only a handful of runnable processes, CFS is perfectly fair."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 少量可运行进程时完全公平
- **备注:** `handful` = 一把/少量；`a handful of` 表"少数几个"。本句：常见情况下只有**少数**可运行进程时，CFS 是绝对公平的。近义：`a few`、`a small number of`。反义：`a large number of`、`myriads of`（无数）。

### penalty
- **n.** 惩罚，罚，代价（文中 1/3 penalty = 受到 1/3 的削减/损失 1/3 份额）
- **原型:** penalty（本词即原形，名词；penal adj. 刑罚的 + -ty；pen- 惩罚，源自拉丁 poena）
- **原句:** "In this case, the weights work out to about a 1/3 penalty for the nice-5 process."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — nice 值权重代价
- **备注:** 本句：nice-5 进程相对默认 nice-0 进程，权重折算下来约"**损失 1/3**"(即只拿到约 2/3 的处理器时间)。`penalty` 在算法/性能语境常译"代价/折损"，而非法律上的"刑罚"。搭配：`a penalty for`、`impose a penalty`。同源：penal (adj. 刑罚的)、penalize (v. 处罚)。

### normalize
- **v.** 归一化，使标准化（文中 normalized by = 被…除以/按…归一化；加权标准化）
- **原型:** normalize（本词即原形，动词；normal adj. 正常的/标准的 + -ize 使… → 使标准化/归一化）
- **原句:** "The vruntime variable stores the virtual runtime of a process, which is the actual runtime normalized (or weighted) by the number of runnable processes."
- **出处:** Chapter 4 (Process Scheduling)，p.51（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — vruntime 定义
- **备注:** `normal` (adj.) 正常的/标准的；`-ize` 使…。本句：vruntime 是"实际运行时间**除以（归一化于）**可运行进程数"得到的（也可理解为加权）。这是 CFS 核心：把绝对运行时间按负载归一，使公平性可比。名词：`normalization`；形容词：`normalized`（归一化的）。近义（算法）：`scale`、weight-normalize。

### succession
- **n.** 连续，依次（in succession = 接连地/一个接一个；文中 run each process in succession = 顺序逐个运行）
- **原型:** succession（本词即原形，名词；suc- (sub-, 随后) + cess (走，源自 cedere) + -ion → 随后走 = 连续）
- **原句:** "Because processors are not capable of perfect multitasking and we must run each process in succession, CFS uses vruntime to account for how long a process has run."
- **出处:** Chapter 4 (Process Scheduling)，p.51（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 为何需要 vruntime
- **备注:** `cess` = 走（同根：proceed、access、concession）。`in succession` = 连续地/依次。本句：CPU 无法完美多任务，只能**依次**逐个运行进程。搭配：`in succession`、`a succession of`。形容词：`successive`（连续的，如 successive processes）。

### ought
- **modal v.** 应当，应该（情态动词；ought to + 原形 = 应该；文中 how much longer it ought to run = 它还该运行多久）
- **原型:** ought（本词即原形，情态动词；源古英语 ahte，与 owe 同源）
- **原句:** "Because processors are not capable of perfect multitasking and we must run each process in succession, CFS uses vruntime to account for how long a process has run and thus how much longer it ought to run."
- **出处:** Chapter 4 (Process Scheduling)，p.51（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 为何需要 vruntime
- **备注:** `ought` 是情态动词，后接 `to + 动词原形`（ought to do）。本句 `how much longer it ought to run` = "它还应当运行多久"。与 `should` 近义，但 `ought` 更偏"按道理/职责应当"。注意：ought 后必须带 to（不像 must/can 直接加原形）。

### indicator
- **n.** 指示物，指标，标志（文中 an indicator of = …的指示/标志）
- **原型:** indicator（本词即原形，名词；indicate v. 指示 + -or 施事物 → 指示物）
- **原句:** "In this manner, vruntime is an accurate measure of the runtime of a given process and an indicator of what process should run next."
- **出处:** Chapter 4 (Process Scheduling)，p.50（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — vruntime 作用
- **备注:** `indicate` (v.) 指示/表明；`-or` 表物。本句：vruntime 既是运行时间的准确度量，也是"下一个该运行哪个进程"的**指示标志**。搭配：`an indicator of`、`key indicator`。近义：`sign`、`metric`、`signal`。

### logarithmic
- **adj.** 对数的（logarithmic in time = 时间复杂度是对数级的；即 O(log N)）
- **原型:** logarithmic（本词即原形，形容词；logarithm n. 对数 + -ic）
- **原句:** "Specifically, obtaining a node identified by a given key is logarithmic in time as a function of total nodes in the tree."
- **出处:** Chapter 4 (Process Scheduling)，p.53（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 红黑树查找复杂度
- **备注:** `logarithm` = 对数（log- 计算/比率 + arithmos 数）。本句：按 key 查找红黑树节点，时间复杂度是**对数级**的（随节点总数增长而 log 增长，即 O(log N)）。呼应前文 traverse 的 O(height) = O(log N)。近义术语：`O(log n)`、`sublinear`。反义：`linear`（线性的 O(N)）、`exponential`（指数的）。

### arbitrary
- **adj.** 任意的，武断的，随意的（文中 somewhat arbitrary = 多少有点随意/缺乏严格依据）
- **原型:** arbitrary（本词即原形，形容词；arbit- (判断/裁决，源自拉丁 arbiter) + -ary → 凭判断的 = 任意的）
- **原句:** "Although these defaults are somewhat arbitrary (on i386, they are rumored to be Linus's configuration!), they provide a good start if you have never configured the kernel."
- **出处:** Chapter 2 (Kernel Configuration)，**p.15**（本书句子，注意非 Ch.4）
- **小标题:** Kernel Configuration — 默认配置
- **备注:** ⚠️ **句子来源判定**：你写的是"第四章"，但本书首次出现实际在 **Ch.2 p.15**（内核配置默认值是"随意的"）。Ch.4 未检索到该词首次出现，故按工作流以真实首次出处记 Ch.2。本意：arbit- = 裁决/判断（同根：arbitrate 仲裁）→ 凭个人判断而定 = 任意的/武断的。近义：`random`（随机的，但 arbitrary 偏"无依据"而非"随机"）、`ad hoc`。

### traverse
- **v.** 遍历，横穿（文中 traverse the tree = 遍历树；not actually traverse = 并不真正遍历）
- **原型:** traverse（本词即原形，动词；trans- (横过) + vers (转，源自 vertere) → 横着转过 = 横穿/遍历）
- **原句:** "Note that __pick_next_entity() does not actually traverse the tree to find the leftmost node, because the value is cached by rb_leftmost."
- **出处:** Chapter 4 (Process Scheduling)，p.53（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — 进程选择算法
- **备注:** `trans-` 横过 + `vers` 转（同根：reverse、universe、convert）。本句：CFS 选下一个进程时**并不真正遍历**红黑树找最左节点，因为该值已被 `rb_leftmost` 缓存。算法语境高频词：`traverse a tree/graph`（遍历树/图），如 in-order/pre-order traversal（中序/前序遍历）。名词：`traversal`。

---

## 2026-08-19

### in relative terms
- **phrase** 相对地，以相对（而非绝对）的方式（in relative terms = 相对而言）
- **原型:** in relative terms（固定短语；relative 形容词"相对的"，terms 此处指"表述/意义上"）
- **原句:** "Because nice values are most commonly used in relative terms (as the system call accepts an increment, not an absolute value), ..."
- **出处:** Chapter 4 (Process Scheduling)，p.48（本书句子）
- **小标题:** Process Scheduling in Unix Systems
- **备注:** `relative` (adj.) 相对的（↔ absolute 绝对的）；`in ... terms` = 在…意义上/从…角度看。`in relative terms` = 在相对意义上 / 相对而言（不是绝对值）。本句：nice 值通常以**相对**方式使用（系统调用收增量），所以"nicing down by one"的效果取决于起始值——这正是 relative terms 的体现。类似：`in absolute terms`（绝对地）、`in practical terms`（实际上）。

### granularity
- **n.** 粒度，颗粒度（文中 minimum granularity = 最小粒度，即时间片下限/最小调度单位）
- **原型:** granularity（本词即原形，名词；gran- (谷粒，源自拉丁 granum) + -ular (颗粒状的) + -ity → 颗粒程度 = 粒度）
- **原句:** "This floor is called the minimum granularity."
- **出处:** Chapter 4 (Process Scheduling)，p.49（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — minimum granularity
- **备注:** 本句承接前文 `imposes a floor on the timeslice`（给时间片设下限）——这个下限就叫 **minimum granularity（最小粒度）**。即：每个进程分到的 time slice 不能低于这个最小调度单位，否则切换开销 unacceptable。呼应 08-15 记过的 `has a floor of` / `impose` (imposes a floor)。在计算机领域 `granularity` 高频：`coarse-grained`（粗粒度）、`fine-grained`（细粒度）。同根：`granule` (n. 小颗粒)、`granular` (adj. 颗粒状的)。

### granulate（非书中词，仅词根关联）
- **v.** 使成颗粒，使粒化（granularity 的动词同根词）
- **原型:** granulate（本词即原形，动词；gran- (谷粒) + -ulate 使… → 使成颗粒）
- **原句:** （书中未出现，无原句）
- **出处:** 无（Ch.4 未检索到；用户要求"顺便记录"作关联记忆）
- **小标题:** 词根关联（gran- 族）
- **备注:** ⚠️ **非书中词**：`sentence_lookup.py` 在本书中未命中 `granulate`，故无原句、无真实出处，仅作 `granularity` 的动词同根补充，便于记忆家族：`granum` (谷粒) → `granule` (小颗粒) / `granular` (adj. 颗粒状的) / `granularity` (n. 粒度) / `granulate` (v. 使粒化)。按工作流，正式词汇须源于书中句子，此条为衍生记忆，复习时留意它与 `granularity` 的派生关系即可。

### generic
- **adj.** 通用的，一般的，与具体实现无关的（文中 generic with respect to scheduler classes = 对各调度器类通用/不绑定某类）
- **原型:** generic（本词即原形，形容词；gen- (种/类，源自拉丁 genus) + -eric → 属于某类的 = 通用的；与 general 同源但语义侧重不同）
- **原句:** "schedule() is generic with respect to scheduler classes. That is, it finds the highest priority scheduler class with a runnable process and asks it what to run next."
- **出处:** Chapter 4 (Process Scheduling)，p.57（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — schedule() 与调度类
- **备注:** **generic vs general 区别**（你点名的重点）：
  - `general` = 广泛的、总体的、非专门的（general purpose 通用目的；general idea 大致想法）。强调"覆盖面广、不细分"。
  - `generic` = 通用的、与具体类型/实现无关的（generic function 泛型函数；generic code 不依赖具体子类的代码）。强调"抽象掉具体差异、可套用多种情况"。
  - 本句 `generic with respect to scheduler classes` = schedule() 对**所有调度器类一视同仁**，不写死针对某一类——正是 generic 的"与具体类型无关"义，不是 general 的"广泛"义。
  - 近义对照：generic ≈ universal / type-agnostic；general ≈ broad / overall。
  - 词根同宗：gen- (种/生) 也见于 generate、genus、gentle。

### with respect to（短语）
- **phrase** 关于…，就…而言，在…方面（固定搭配；= regarding / concerning / as regards）
- **原型:** with respect to（固定短语；respect n. 方面/关系，源自拉丁 respicere 回头看 → 在某方面看 = 关于）
- **原句:** "Although this book discusses the 2.6.34 kernel, I have made an effort to ensure the material is factually correct with respect to the 2.6.32 kernel as well."
- **出处:** Chapter 3 (Process Management)，**p.25**（本书句子，注意首次出现不在 Ch.4）
- **小标题:** Process Management — 内核版本说明
- **备注:** ⚠️ **句子来源判定**：你给的 Ch.4 句 `schedule() is generic with respect to scheduler classes` 也含此搭配，但本书**首次出现实际在 Ch.3 p.25**（"就 2.6.32 内核而言也正确"）。按工作流以真实首次出处记 Ch.3，Ch.4 用法仅作关联。近义：`regarding`、`concerning`、`in terms of`（回忆 08-15 记过）、`as for`。结构：with respect to + 名词（就某名词而言）。

### otherwise
- **adv.** 在其他方面；除此以外（你点名的"非然而"义）；作前缀/形容词修饰 = 其他状态的（如 otherwise-idle = 原本空闲的）
- **原型:** otherwise（本词即原形，副词；other 其他的 + wise (方式/…般，源自古英语 wisan) → 以其他方式 = 在其他方面）
- **原句:** "The only important part of the function—which is otherwise too uninteresting to reproduce here—is its invocation of pick_next_task()."
- **出处:** Chapter 4 (Process Scheduling)，p.57（本书句子）
- **小标题:** CFS (Completely Fair Scheduler) — schedule() 实现
- **备注:** **otherwise 的多义**（你点名的重点）：
  - 常见义①：**然而 / 否则**（连词/副词，表转折或条件结果）：`Do it now, otherwise you'll regret.`（否则你会后悔。）
  - 你点名的义②：**在其他方面 / 除此以外**（副词，= in other respects）：本句 `which is otherwise too uninteresting` = "这个函数（在其他方面/除此之外）太无趣而不值得在此重印"。即"除了那个重要部分，其余都不值得抄"。
  - 复合用法③：**作形容词前缀 = 处于其他状态的**：`otherwise-idle PDP-7`（Ch.1 p.1）= 原本空闲的 PDP-7（other than being idle 之外）。本书首次出现其实是这个 `otherwise-idle`，但义项与你问的不同，故主例用你给的 Ch.4 句（义项②匹配）。
  - 小结：otherwise ≠ 只有"然而"。它在句中位置决定义——句末常"否则"，句中修饰形容词/名词常"在其他方面"。

### reproduce
- **v.** 复现，重现，复制（文中 = 把问题/代码原样重现出来）
- **原型:** reproduce（本词即原形，动词；re- (再/回) + produce 生产/制造 → 再生产 = 复现/重现）
- **原句:** "Most of this chapter's techniques presume that you can reliably reproduce the bug."
- **出处:** Chapter 17 (Debugging)，**p.363**（本书句子，注意首次出现不在 Ch.4）
- **小标题:** Debugging — 复现 bug
- **备注:** ⚠️ **句子来源判定**：你给的 Ch.4 句 `too uninteresting to reproduce here` 也含此词，但本书**首次出现实际在 Ch.17 p.363**（调试章"可靠复现 bug"）。按工作流以真实首次出处记 Ch.17，Ch.4 用法作关联。本义：re- (再) + produce (生产) → 再次产生 = 复现/重现（实验可复现性）。在计算机语境：`reproduce a bug` = 复现一个 bug（稳定触发）；`reproduce results` = 复现结果。名词：`reproduction`；形容词：`reproducible`（可复现的，如 reproducible build）。你给的 Ch.4 句 `reproduce here` = 在此（书中）重印/重现该函数代码。

### associate
- **v.** 关联，使联系（你给的 associated 是过去分词/形容词；按原型规则记 associate 原型；文中 (be) associated with = 与…相关联）
- **原型:** associate（本词即原形，动词；as- (ad-, 朝向) + soci (同伴，源自拉丁 socius) → 结伙 = 关联/联合；你打的 associated 是过去分词，按工作流"记原型不记变化"记 associate）
- **原句:** "As discussed in the previous chapter, two states are associated with sleeping."
- **出处:** Chapter 4 (Process Scheduling / Wait Queues)，p.58（本书句子；书中 associated 首次出现在 Ch.1 p.5）
- **小标题:** Wait Queues — 睡眠状态引言
- **备注:** ⚠️ **原型规则**：你输入的是 `associated`（过去分词/形容词），但工作流规定新词记**原型**不记变化形态，故主键记 `associate`，example 用你指定的 Ch.4 句。本句 `two states are associated with sleeping` = "两种状态与睡眠**相关联**"，`associated` 是被动/形容词化过去分词，搭配 `associated with X`（与 X 关联）。书中 `associated` 首次出现更早：Ch.1 p.5 `not associated with any process`（不与任何进程关联）。常用搭配：`associated with`、`associate A with B`（把 A 与 B 联系起来）。名词：`association`（协会/关联）；形容词：`associative`（联想的，如 associative array 关联数组）。同根：society（社会）、social（社会的）。

---
