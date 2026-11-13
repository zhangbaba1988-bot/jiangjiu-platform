<template>
  <div class="knowledge">
    <h1 style="font-size:32px; color:#333; margin-bottom:16px;">酱酒知识库</h1>

    <!-- Loading -->
    <div v-if="loading" style="text-align:center; padding: 80px 0;">
      <div style="font-size: 48px; margin-bottom: 16px;">⏳</div>
      <p style="color: #999; font-size: 16px;">加载中...</p>
    </div>

    <!-- Error -->
    <div v-else-if="error" style="text-align:center; padding: 80px 0;">
      <div style="font-size: 48px; margin-bottom: 16px;">⚠️</div>
      <p style="color: #e74c3c; font-size: 16px;">{{ error }}</p>
      <button @click="fetchData" style="margin-top:16px; padding:8px 24px; border-radius:20px; border:2px solid #8B4513; background:#8B4513; color:white; cursor:pointer;">重新加载</button>
    </div>

    <template v-else>
      <div style="margin-bottom:32px; display:flex; gap:12px; flex-wrap:wrap;">
        <button 
          v-for="cat in categories" 
          :key="cat.id"
          @click="currentCategory = cat.id"
          :style="{
            padding: '10px 24px',
            borderRadius: '20px',
            border: currentCategory === cat.id ? '2px solid #8B4513' : '2px solid #ddd',
            background: currentCategory === cat.id ? '#8B4513' : 'white',
            color: currentCategory === cat.id ? 'white' : '#333',
            cursor: 'pointer',
            fontSize: '14px'
          }"
        >
          {{ cat.name }} ({{ getArticleCount(cat.id) }})
        </button>
      </div>
      
      <div v-if="currentArticles.length === 0" style="text-align:center; padding: 60px 0; color: #999;">
        <div style="font-size: 48px; margin-bottom: 16px;">📭</div>
        <p>暂无内容</p>
      </div>

      <div v-else class="article-list">
        <router-link 
          v-for="article in currentArticles" 
          :key="article.id" 
          :to="'/knowledge/' + article.id" 
          class="article-row"
        >
          <span class="a-icon">{{ article.icon || getIcon(article.category) }}</span>
          <div class="a-body">
            <span class="a-title">{{ article.title }}</span>
            <span class="a-summary">{{ article.summary }}</span>
          </div>
          <span class="a-meta">{{ formatViews(article.views) }} 阅读</span>
        </router-link>
      </div>
    </template>

  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { knowledgeApi } from '@/api'

const loading = ref(true)
const error = ref(null)
const allArticles = ref([])

const categories = [
  { id: 'all', name: '全部' },
  { id: 'culture', name: '酱酒文化' },
  { id: 'craft', name: '酿造工艺' },
  { id: 'tasting', name: '品鉴收藏' },
  { id: 'industry', name: '行业知识' }
]

const currentCategory = ref('all')

const currentArticles = computed(() => {
  if (currentCategory.value === 'all') {
    return allArticles.value
  }
  return allArticles.value.filter(a => a.category === currentCategory.value)
})

const getArticleCount = (catId) => {
  if (catId === 'all') {
    return allArticles.value.length
  }
  return allArticles.value.filter(a => a.category === catId).length
}

const getIcon = (category) => {
  const icons = { culture: '📜', craft: '📖', tasting: '👃' }
  return icons[category] || '📄'
}

const formatViews = (views) => {
  if (views >= 10000) {
    return (views / 10000).toFixed(1) + '万'
  }
  return String(views)
}

async function fetchData() {
  loading.value = true
  error.value = null
  try {
    const res = await knowledgeApi.getList({ page: 1, page_size: 50 })
    allArticles.value = res.data.list || []
  } catch (e) {
    allArticles.value = [
      {id:'klg_111',title:'茅台下调多款产品线下售价，精品、马茅与i茅台实现同价',category:'industry',icon:'📈',summary:'11月13日茅台下调经销商代售非标产品线下价，对齐i茅台：精品茅台2410→2359元/瓶、马茅1951→1899元/瓶；飞天（1634元/瓶）仍为每日两抢模式。11月11日起16款非标产品转全天动态补货“日常售卖”。王莉：把流通囤炒的“买不到”当“稀缺”是误解，稀缺源自不可复制的生态。前三季度直营占比56.36%、i茅台酒类收入+361.42%、合同负债降至20.84亿元（-74%）；股价1435.26元、市值1.79万亿。',views:0},
      {id:'klg_112',title:'成交额大涨的双11，白酒批价为何站住了？',category:'industry',icon:'📈',summary:'今年双11线上酒类成交大涨（京东开门红+30%：珍酒+121%、郎酒老酒+370%；天猫闪购+265%），但核心批价未击穿：53度飞天2026-11-11批价约1675元，较2025年11月的约1640元回升约35元，站稳1600元上方；第八代五粮液、青花20、梦之蓝M6窄幅企稳。动因：新规合规标尺拉齐+茅台数次提价（1560→1690元）+i茅台动态补货；洋河清1000多家违规代理、汾酒设窜货回购、水井坊经销商94→66家。主要酒企前三季度现金回款-18.5%但Q3单季收窄至-6.5%。业内提醒：放量多为渠道库存释放，价盘企稳是阶段性结果。',views:0},
      {id:'klg_113',title:'双11头部酒企动销双位数增长！机构：聚焦头部酒企率先企稳机会',category:'industry',icon:'📈',summary:'京东10月8日—11月11日酒类成交整体+25%：茅台/五粮液/泸州老窖+10%/+13%/+10%，金沙+85%，习酒老酒+240%；销售榜前三为茅台、五粮液、汾酒。华泰：2026Q3白酒19家营收699亿元（-10.0%）、净利243亿元（-13.0%），出清行至下半场；中信：Q3基金白酒持仓占比提升最明显；中金：“强厂商、弱渠道”决定“强繁荣、缓出清”，调整已近尾声。机构共识从“是否见底”转向“谁先走出来”，建议行业底部增加头部酒企配置。',views:0},
      {id:'klg_114',title:'峨上威士忌正式投产：郎酒三大酒庄矩阵成型',category:'industry',icon:'📈',summary:'11月6日郎酒峨上威士忌酒厂投产，年产能一万吨（1万千升纯酒精），为国内单一麦芽威士忌产能第一；继郎酒庄园、龙马酒庄后第三座酒庄。工艺对齐苏格兰单一麦芽体系：英国Briggs负责工艺设计，苏格兰进口麦芽+西班牙认证雪莉桶；格兰帝前总经理及首席酿酒师Iain McAlister出任峨上总经理兼首席酿酒师。汪俊林透露项目总投将达百亿元，郎酒“酱香、兼香、威士忌”三大品类协同并进。',views:0},
      {id:'klg_115',title:'从规模跃进到价格探底：次高端白酒为何最先“倒下”？',category:'industry',icon:'📈',summary:'次高端（300~800元）规模2025年约1800亿元、占白酒市场约1/4，但库存难消化、价格倒挂严重。上压下挤：茅台1935、青花郎、君品习酒等千元档成交价跌破600元，挤压天花板；300~500元宴席场景被100~300元产品平替（山东市场下移，100~300元扩容25%~30%）；500~800元政商务收缩，成为“生存最困难”价格带。剑南春等次高端大单品多跌至400元内；舍得/水井坊2025高档酒吨价-21.61%/-17.75%。四条出路：C端转型（开瓶率考核）、场景深耕（婚宴）、精简SKU（酒鬼酒砍60%低质SKU）、年轻化（五粮液一见倾心累计破5亿）。',views:0},
      {id:'klg_110',title:'茅台国际化路径：从产品出口到品牌出海，覆盖67个国家和地区',category:'culture',icon:'📜',summary:'人民日报报道茅台国际化：2025年国外市场营收约48.50亿元，截至2026年9月产品覆盖67个国家和地区，东南亚销量同比增超4倍、免税渠道销量翻番。品质端以15.03平方公里核心产区、30道工序165个工艺环节、至少5年出厂为底；2024年6月获EFQM全球奖七钻，MSCI ESG评级保持A级；2025年至今海外社媒曝光超5.1亿人次。',views:0},
      {id:'klg_107',title:'白酒板块19个交易日涨14.92%：估值修复，还是基本面反转？',category:'industry',icon:'📈',summary:'9月30日以来19个交易日申万白酒指数累计涨14.92%（同期上证跌5.02%），贵州茅台累涨16.47%重回1400元上方。11月2日指数PE(TTM)22.86倍、处近十年30.63%分位，股息率4.16%。渠道端河南、山东、广东、安徽多地酒商库存同比降10%-20%，部分终端压缩至1-2个月；飞天茅台批价稳定在1700-1750元。机构强调本轮是估值修复而非基本面反转。',views:0},
      {id:'klg_106',title:'库存出清持续推进：19家酒企前三季营收2609亿元，行业进入磨底期',category:'industry',icon:'📈',summary:'2026三季报收官：19家公司前三季度合计营收2609.17亿元(-7.39%)、归母净利974.49亿元(-8.9%)。茅台Q3营收402.67亿元(+3.08%)、净利199.51亿元(+3.78%)；今世缘Q3营收22.30亿元(+15.54%)、净利4.22亿元(+31.59%)；迎驾贡酒Q3营收+4.25%、净利+8.58%，古井贡酒、口子酒业营收增长。中信证券称处于磨底后期、库存出清尾声；蔡学飞提醒终端库存回落至1-3个月主要靠酒厂控货与渠道减囤，非终端消费实质反转。',views:0},
      {id:'klg_108',title:'白酒三季报观察：最弱三季报里的三重积极信号',category:'industry',icon:'📈',summary:'每经梳理三季报后的三个信号：①三季度主动权益基金白酒持仓环比+0.42pct至1.38%，主要消费基金白酒持仓环比+2.71pct至13.92%；②白酒板块Q3营收692亿元(-10.0%)、净利243亿元(-13%)，降幅较Q2收窄，茅台Q3营业总收入410.06亿元(+3%)、净利199.51亿元(+3.78%)；③Wind白酒指数PE(TTM)由6月底17.78倍修复至22.81倍，仍处历史底部。',views:0},
      {id:'klg_109',title:'京东名酒双11开门红成交额增30%：珍酒涨121%，郎酒老酒涨370%',category:'industry',icon:'📈',summary:'京东名酒“双11”开门红（10月29日0时至11月1日24时）成交额同比增长30%，全域曝光超8亿。品牌端茅台+23%、泸州老窖+35%、珍酒+121%、郎酒老酒+370%、湘窖+278%；单品端茅台飞天43度500ml×6成交额增900%、2021年飞天整箱装增1200%、舍得品味（五代）增1009%。',views:0},
      {id:'klg_101',title:'白酒三季报复盘：告别压货，决战开瓶',category:'industry',icon:'📈',summary:'2026三季报收官：茅台Q3营收402.67亿元(+3.08%)、净利199.51亿元(+3.78%)单季双正，前三季营收1309.71亿元(+1.96%)、净利644.67亿元(-0.25%)。今世缘Q3净利+31.59%、迎驾贡酒+8.58%，区域酒企率先修复；600元以上政商务仍下滑、200-400元次高端降幅放缓、200元以下持平。行业考核重心从渠道进货量转向真实开瓶，宴席与开盖扫码返利成为主战场。',views:0},
      {id:'klg_102',title:'国台破局之道：从创新产品、构建市场秩序到回归消费者价值',category:'industry',icon:'📈',summary:'酱酒从规模扩张转向精细化竞争，国台的应对是产品、渠道、C端三条线同时下手：10月21日“酱香型白酒品质提升及创新产品研发关键技术研究”通过中国酒业协会科技成果鉴定、整体技术达国际领先；形成“一体两翼”产品格局，9月推出以中国大曲高温固态发酵工艺酿造的国台·尚牌威士忌；C端以创调大赛、919国粉节、抖音挑战赛（播放2.3亿次）拉动开瓶；渠道端提“通之商道”重构厂商秩序。',views:0},
      {id:'klg_103',title:'茅台提价，为何暖不到其他高端白酒？',category:'industry',icon:'📈',summary:'飞天今年两轮提价累计+200元（1169→1269→1369），但普五维持1019元、国窖1573维持980元，茅台1935、青花郎、君品习酒、五粮液1618等千元档新贵无一幸免。渠道价差从2021年峰值约2100元压缩到不足300元，提价空间来自被渠道截留的溢价而非终端涨价。普五以“即打即返”变相降价219元换放量，国窖1573两次让利保价但出货被挤压，H1中高档酒销量降42.5%。',views:0},
      {id:'klg_104',title:'仁怀拟吊销149家酒类企业营业执照：产区“空壳公司”批量出清',category:'industry',icon:'📈',summary:'10月22日仁怀市市场监督管理局发布2026年第三批次拟吊销营业执照公告，拟吊销329户经营主体，其中酒类相关企业149家，涵盖酒业公司、酿酒作坊。依据是连续2年未报送年报、列入经营异常名录未改正、登记地址失联，属典型“僵尸企业”退出情形。监管意在挤压产区空壳企业空间，遏制借“茅台镇”招牌挂靠、贴牌套利。',views:0},
      {id:'klg_105',title:'茅台“稀缺”之辩：飞天多地动销增超10%，节后批价未现跳水',category:'industry',icon:'📈',summary:'双节期间飞天多地终端动销同比增长超10%，终端零售均价1802元/瓶，散瓶批价节前1750-1760元、节后回落至1720-1740元，未现往年跳水。稀缺性的三重约束仍是15.03平方公里产区、五年出厂周期（30道工序165环节）、设计产能46395吨已是满负荷。单瓶价差从2021年约2200元压缩到约340元：改革拆掉的不是稀缺，而是“分配稀缺”。',views:0},
      {id:'klg_093',title:'出口额同比增长159.36%：仁怀酱酒出海的“杯中之变”',category:'industry',icon:'📈',summary:'2026年1-9月仁怀地方白酒出口额1494.63万元，去年同期576.28万元，同比增159.36%，出口覆盖10国+港澳2地。6月挂牌贵州首家县级白酒出口外贸综合服务平台，截至10月已助12家企业办出口资质、完成2.19万升出口（552.44万元）；全市170余家企业具备外贸资质。渠道端：香港展示中心入驻34款酒、首发“仁怀1935酒海外版”；越南胡志明16家企业参展签3000余万元意向单；国台158桶原酒报关出口美国，货值485.49万元。产品形态从整瓶酒扩展到酱香威士忌、鸡尾酒基酒。',views:0},
      {id:'klg_094',title:'白酒“报表底”与“动销底”之间的距离，比想象中更远',category:'industry',icon:'📈',summary:'三季度多数酒企收入利润双降（五粮液、泸州老窖降幅25%—70%），茅台收入微增0.5%、利润降3%，古井、今世缘逆势增长。机构判断：报表端调整幅度大于实际动销下滑，属企业主动压缩报表而非需求崩塌。微观证据是八代普五批价从二季度710—730元回升至800元、渠道库存维持1—2个月。文章给出三个前置跟踪指标：主流单品批价、渠道库存水位、酒企回款节奏。',views:0},
      {id:'klg_095',title:'3000亿库存压顶，白酒行业正在集体“拆弹”',category:'industry',icon:'📈',summary:'中国酒业协会数据：全行业库存破3000亿元、平均周转900天。厂家去库存分“真去化”与“假去化”：真去化靠控量（水井坊渠道库存砍约50%、洋河库存量降38.32%）、开瓶配额（国窖1573经销商库存从7个月压到1.5—2个月）、货权归厂（习酒先货后款+佣金制、茅台非标代售5%服务费、金沙摘要零压货联营）；假去化靠降价搭赠，赠送比例冲到40%，只是把库存换了主人。华创判断2026主动出清、2027才见拐点。',views:0},
      {id:'klg_096',title:'白酒去库存：酒商当下最现实的必修课',category:'industry',icon:'📈',summary:'从经销商视角讲去库存的三重风险（现金流锁死、低价甩货击穿价盘、存放导致跑酒盒损）与两个常见极端（死扛不降价、盲目大幅甩卖）。给出可操作方法：按流通快慢分层、滞销品做组合套餐进烟酒/宴席/团购、整箱散瓶分开报价、控制出货节奏避免冲击本地价盘，并强调选渠道要当面验货、透明报价、现款结算，最终目标是盘活现金流而非不计代价清仓。',views:0},
      {id:'klg_097',title:'一座县级市拿下全国酱酒产值48.2%：酱酒产区为何难以复制',category:'craft',icon:'🔬',summary:'仁怀以一座县级市占全国酱酒总产值48.2%。文章拆解“产区不可复制”的六道壁垒：赤水河谷微生物群落无法移植、赤水河水源微量元素差异、红缨子糯高粱（皮厚支链淀粉高耐九蒸八酵）与高温大曲对气候的依赖、堆积发酵靠感官经验、坤沙基酒至少存3年（高端5—10年）的重资产长周期、熟练工人与上下游配套、产地品牌认知。结论：资本厂房是快变量，风土/工人/配套/基酒/认知是慢变量，复制集群难、做特色产区仍有机会。',views:0},
      {id:'klg_098',title:'贵州安酒祈安大典暨2027年度生产投粮下沙仪式：把“会场”搬进车间',category:'industry',icon:'📈',summary:'10月28日，第五届贵州安酒祈安大典暨2027年度生产投粮下沙仪式在习水县土城镇赤水酒谷8号厂房举行，首次把仪式搬进生产车间并新增观景台俯瞰万吨酒库。总裁田立刚称“今天的每一杯酒都至少是五年前的品质坚守”。文章披露安酒在重阳下沙季坚定投产、经销商以新商为主，并提出“厂—商—消费者”三张拼图：不追风口做价值、动销第一、协同让经销商与消费者获益。',views:0},
      {id:'klg_099',title:'赤水河畔的时序与选择：从重阳祭水看仁怀酱酒产区的产业逻辑',category:'culture',icon:'📜',summary:'重阳赤水河由浊转清，茅台镇祭水开酿。文章去神秘化解读祭水大典：它标记的是不可压缩的工艺起点，把“水—粮—工艺—时间—消费”串成产业链条。三条线索：不能压缩的工艺时间（对比干邑法定陈酿年限、瑞士机械表）、不可让渡的生态底线（仁怀产能“加减法”：新增优质产能、清退低效产能）、正在回归的消费价值（从宴请悦人转向日常悦己，回归饮用属性与合理价格）。祭水已升格省级非遗。',views:0},
      {id:'klg_100',title:'白酒行业周期复盘与2027年复苏预判（观点）',category:'industry',icon:'📈',summary:'以“渠道库存是行业蓄水池”为主线复盘本轮调整：上行期涨价—囤货—紧俏—再涨价，下行期需求走弱—库存积压—价格下跌—动销更弱。传导路径为高端（茅台市场价从峰值近4000元回落至1700元左右）→次高端（舍得、酒鬼酒、水井坊，股价较高峰跌超80%）→百元大众价位。作者判断2027年开启复苏，且由下至上、结构化：百元价位先恢复、次高端次之、高端最后温和修复。属个人分析观点，非企业披露数据。',views:0},
      {id:'klg_090',title:'三季报揭开白酒真相！茅台走出独立行情，五粮液暴露深层隐忧',category:'industry',icon:'📈',summary:'2026年白酒三季报解读：五粮液三季度单季营收同比下滑超37%、净利接近腰斩，近10亿净利中约5亿来自利息理财等收益，主业净利不足5亿；前三季度经营现金流净额仅4600多万、同比暴跌近99.8%，渠道基本停止主动打款。对照之下茅台Q3净利仍+3.2%正增长。文章结论：行业彻底分化，茅台是稀缺资产，其余白酒是周期商品，拐点信号只有渠道库存大幅下降、批价企稳、现金流回暖三条。',views:0},
      {id:'klg_091',title:'三季报落地，白酒板块是利空出清还是下跌中继？',category:'industry',icon:'📈',summary:'用2026三季报数据量化复盘白酒板块：茅台Q3净利+3.2%、渠道库销比约1.2个月（健康）；五粮液Q2净利-17.6%收窄至Q3的-8.3%，泸州老窖Q2 -15.2%收窄至Q3 -6.7%，两家均为主动收缩发货保价盘；今世缘Q3净利转正+2.8%、迎驾现金流上行；舍得/水井坊仍下滑15%以上、库销比超3.5个月警戒线。板块PE处近十年10%分位附近。结论：三季度大概率是本轮报表压力底，优先库存去化顺利、现金流扎实的区域龙头。',views:0},
      {id:'klg_092',title:'酱酒产业和市场观察报告发布：2025年中国酱酒产能同比降23%',category:'industry',icon:'📈',summary:'权图酱酒工作室2月24日发布《2025-2026年度中国酱酒产业和市场观察报告》：2025年中国酱酒产能约50万千升、同比下降23%，占全国白酒产量354.9万千升的14%；销售收入2350亿元（-2.08%），利润约980亿元（+1.03%），呈“量减利增”。优质酱酒（大曲坤沙基酒）产能约35万千升；2025年下沙投产的大曲坤沙产能市场释放期集中在2030年。预估茅台2025年营收超1800亿、郎酒/习酒各超180亿、珍酒/国台超30亿；报告认为酱酒战略投资机会已关闭，年份酱酒是最大蓝海。',views:0},
      {id:'klg_088',title:'一场重阳下沙大典，照见中国白酒的世界观',category:'industry',icon:'📈',summary:'2026郎酒重阳下沙大典的长期主义解读：优质酱酒贮存32.5万吨、2027年投放不超3.2万吨（红运郎仅300吨）；十余年培育“郎糯红”系列高粱，川南建60余万亩种植基地；八年搭出18个科创平台，在酱香郎酒中检测到3927种风味组分；天宝洞珍稀纪年1977（50年洞藏基酒≥70%、全球30瓶、12万元/瓶）与1987（40年、50瓶、98999元）分年发售。',views:0},
      {id:'klg_089',title:'重阳下沙，一瓶酱酒为何要等一年？',category:'craft',icon:'🔬',summary:'酱酒工艺科普：下沙的“沙”是行话，指破碎后的红缨子糯高粱——粒小、皮厚、支链淀粉含量高，最耐蒸煮，能扛住九次蒸煮；“12987”即1年周期、2次投料、9次蒸煮、8次发酵、7次取酒；重阳下沙因赤水河汛后水清、气温湿度利于微生物发酵；新酒坛贮少则三年、多则五六年，从重阳下沙到端上餐桌常常要等上五年以上。',views:0},
      {id:'klg_082',title:'郎酒重阳下沙大典公布最新家底：酱酒贮存32.5万吨，红运郎明年仅投放300吨',category:'industry',icon:'📈',summary:'2026郎酒重阳下沙大典公布：2025批次产酒5万吨、优质酱酒贮存32.5万吨，2027年投放不超3.2万吨，红运郎仅300吨；同步发布珍稀纪年1977/1987等庄园新品并官宣携手2027年央视春晚。',views:0},
      {id:'klg_083',title:'贵州仁怀：重阳下沙启新酿古法非遗传酱香',category:'craft',icon:'🔬',summary:'重阳时节，省级非遗“仁怀酱香型白酒传统酿造技艺”开启新一轮酿造周期，钓鱼台国宾酒业等上百家酒企恪守12987古法下沙：95℃以上高温润粮、二比八破碎、每甑投粮1500斤，还原“下沙”之名的由来。',views:0},
      {id:'klg_084',title:'重阳满负荷下沙，是仁怀酱酒集团的品质定力',category:'industry',icon:'📈',summary:'10月17日仁怀酱酒集团2026—2027年度生产季下沙，旗下各生产基地同步满负荷投粮；在行业深度调整、渠道去库存背景下，以稳定生产节奏重申“品质是穿越周期的底气”。',views:0},
      {id:'klg_085',title:'贵州仁怀以“质”为锤锻造过硬酱酒产业链',category:'industry',icon:'📈',summary:'仁怀推行“政府统筹、部门监管、企业主责、标准引领、品牌赋能”五位一体模式，构建原料种植到酒旅融合的全链条质量联动体系；红缨子高粱收购合格率、订单执行率均达100%，2024年入选全国百个质量强链重点项目。',views:0},
      {id:'klg_086',title:'跨越两千亿新台阶！仁怀五年之变：稳、进、兴',category:'industry',icon:'📈',summary:'仁怀五年地区生产总值突破2000亿元达2026.43亿元，位列全国百强县市第12位；红缨子高粱种植稳定36万亩、年产值10亿元，带动5万余户农户增收，形成“高粱主导、多业并举”的产区基本盘。',views:0},
      {id:'klg_087',title:'【酒业观察】酱酒退潮后，滋养贵州茅台的仁怀市，要打“淘汰赛”了吗？',category:'industry',icon:'📈',summary:'仁怀10月20日发布第三批拟吊销营业执照告知书，329户经营主体中酒类相关149家；文章回溯酱酒周期：仁怀酱酒产量占全国约六成、利润占行业30%以上，而全国白酒产量已从2016年1358.4万千升降至2025年354.9万千升，产区正进入出清与转型期。',views:0},
      {id:'klg_073',title:'茅台连续十年参展济南中酒展：全系产品集结亮相，为行业注入信心',category:'industry',icon:'🎪',summary:'6月26日-28日，茅台集团将携旗下五大酒业公司全系产品亮相2026济南中酒展，这将是茅台连续第十年参展，展位号3N27。',views:4800},
      {id:'klg_065',title:'中国酒业十五五发展实施方案正式发布：白酒聚焦文化重塑、智能酿造与国际化',category:'industry',icon:'📋',summary:'中国酒业协会发布《中国酒业十五五发展实施方案(2026-2030)》，白酒聚焦文化价值重塑、智能酿造升级与国际化突破三大攻坚战。',views:7280},
      {id:'klg_066',title:'茅台ESG进阶之路：首次入选标普可持续发展年鉴，藏着中国企业价值升维的密码',category:'industry',icon:'🌍',summary:'标普全球CSA发布《可持续发展年鉴2026》，茅台首次入选并获饮料行业最佳进步企业，MSCI ESG评级升至A级为全球白酒行业首家。',views:6820},
      {id:'klg_067',title:'习酒重磅福利：800网点+10万瓶赠酒，以餐酒联动开启营销2.0新变革',category:'industry',icon:'🍽️',summary:'习酒联合美团、大众点评覆盖全国800+餐饮门店，投入近10万瓶赠酒，以窖藏里的三餐四季开启从卖酒到卖生活方式的战略转型。',views:6150},
      {id:'klg_068',title:'仁怀白酒行业警示教育大会：零容忍守护产区金字招牌，茅台董事会平稳换届',category:'industry',icon:'⚖️',summary:'仁怀市召开白酒行业警示教育大会，市长强调零容忍打击违法违规行为；茅台董事会提名陈华等第五届董事候选人；郎酒加大河南样板市场投入。',views:5980},
      {id:'klg_069',title:'山海同酿 侨情共悦：茅台2026年茅友嘉年华在广东赤坎古镇启幕',category:'culture',icon:'🎪',summary:'茅台2026年茅友嘉年华在广东江门开平赤坎古镇盛大启幕，陈华分享守拙匠心、感恩初心、同心筑梦三点感悟，下一站将奔赴四川。',views:5680},
      {id:'klg_070',title:'十一省区消协联合警示：直击变种特供酒乱象，酱酒消费急需去伪存真',category:'industry',icon:'🚫',summary:'陕渝川滇黔等十一省区消协联合发布消费提示，剑指变种特供酒市场毒瘤，明确特供专供类酒水均为假货，呼吁消费者摒弃投机心理。',views:5320},
      {id:'klg_071',title:'1-4月白酒产量下降2.8%：行业调整持续，茅台续签商标许可协议释稳健信号',category:'industry',icon:'📊',summary:'国家统计局数据：1-4月白酒产量119.8万千升同比下降2.8%；茅台续签商标许可协议至2029年；泸州老窖、酒鬼酒发布最新市场策略。',views:4980},
      {id:'klg_059',title:'i茅台四周年：一杯酒、一座桥、一个新生态',category:'industry',icon:'📱',summary:'i茅台上线四周年，累计用户超7000万，从数字营销App升级为消费者、平台、渠道三方共赢的生态枢纽。',views:9520},
      {id:'klg_060',title:'茅台摸到拐点：非标全线上调，白酒回暖信号已现',category:'industry',icon:'📈',summary:'5月i茅台非标茅台酒全线上调60-200元，飞天3月底提价后全系列企稳回升，白酒出口五年翻倍。',views:8750},
      {id:'klg_061',title:'赖世家：从"白酒+"到"AI+"，以数智化重构酱酒消费新场景',category:'industry',icon:'🤖',summary:'赖世家酒业在世界品牌莫干山大会提出以AI技术深度赋能传统酱酒产业，从品质透明、沉浸体验到个性消费全面重构。',views:6230},
      {id:'klg_062',title:'仁怀酱酒千亿产值背后的"六链协同"：从产区优势到经济圈融合',category:'craft',icon:'🔗',summary:'2025年仁怀规上白酒总产值达1177.19亿元，核心战略从内部产能扩张升级为跨区域"六链协同"生态整合。',views:5680},
      {id:'klg_063',title:'酱酒品鉴培训探索产教融合，为产业专业化人才体系筑基',category:'tasting',icon:'🎓',summary:'2026年酱酒品鉴专项职业能力试验性培训班在茅台学院结业，探索产教融合培育酱酒专项技能人才的新路径。',views:4120},
      {id:'klg_064',title:'仁怀上海再推介：酱酒进入"价值深耕"与"生活方式"新阶段',category:'culture',icon:'🏙️',summary:'仁怀在上海浦东举办推介活动，明确提出从"卖产品"向"卖生活方式"转变，标志着酱酒产区竞争进入新维度。',views:5350},
      {id:'klg_072',title:'守一河清水，护万物共生：茅台生态公益再出发',category:'culture',icon:'🌿',summary:'茅台集团将赤水河流域生态保护纳入企业战略核心，从水资源保护到生物多样性维护，以系统性生态公益实践守护酱酒的母亲河。',views:5200},
      {id:'klg_058',title:'酒企"分红+回购+增持"三板斧：护盘还是无奈之举？',category:'industry',icon:'📊',summary:'五粮液350亿股东回报、茅台15亿回购——白酒龙头密集护盘背后，是估值焦虑还是渠道困境？深度拆解白酒行业的资本博弈。',views:8920},
      {id:'klg_074',title:'中国酒业“十五五”发展实施方案正式发布，酱酒产业迎来高质量发展新阶段',category:'industry',icon:'📋',summary:'中国酒业协会发布“十五五”实施方案，白酒聚焦文化价值重塑与智能酿造升级，酱酒产区迎来政策红利。',views:0},
      {id:'klg_075',title:'2026年全国酒业协会座谈会：酱酒产区如何应对理性消费时代',category:'industry',icon:'🏛️',summary:'全国酒协座谈会指出白酒消费进入“三理性”时代，酱酒核心产区仁怀面临产能过剩与消费重构双重挑战。',views:0},
      {id:'klg_076',title:'习酒接棒酒与社会责任当值理事长单位，倡导适量饮酒快乐生活',category:'culture',icon:'🍶',summary:'习酒接任2026年度酒与社会责任当值理事长单位，茅台、习酒等酱酒龙头共倡理性饮酒与社会责任。',views:0},
      {id:'klg_077',title:'茅台ESG进阶之路：从酱酒龙头到中国企业价值升维的典范',category:'industry',icon:'🌿',summary:'茅台持续推进ESG体系建设，从赤水河生态保护到绿色供应链管理，探索酱酒产业可持续发展新范式。',views:0},
      {id:'klg_078',title:'中国酒业品牌创意专委会成立，十五五品牌建设2030行动计划启动',category:'industry',icon:'🎨',summary:'中国酒协品牌创意专委会成立，茅台、泸州老窖等品牌参与，启动十五五品牌建设2030行动计划。',views:0},
      {id:'klg_079',title:'酱香白酒核心工艺：从端午制曲到重阳下沙的传统密码',category:'craft',icon:'🏺',summary:'酱香白酒遵循12987古法工艺，一年周期、两次投料、九次蒸煮、八次发酵、七次取酒，成就独特风味。',views:0},
      {id:'klg_080',title:'酱酒品鉴入门：观色、闻香、品味三步读懂一杯好酱酒',category:'tasting',icon:'🥃',summary:'酱酒品鉴讲究观色、闻香、品味三步法，空杯留香是判断优质酱酒的重要标准。',views:0},
      {id:'klg_081',title:'仁怀酱酒产区：从中国酒都到世界酱香白酒核心产区',category:'craft',icon:'🗺️',summary:'仁怀市拥有506家SC获证酒厂，以1788平方公里孕育出全球唯一的优质酱香白酒产业集群。',views:0},
      {id:'klg_043',title:'抖音金黄桶装酱酒是真老酒吗？新国标说清楚了',category:'tasting',icon:'🛢️',summary:'新国标GB/T 10781.4-2024明确：正宗酱酒清澈透明、无色或微黄，严禁添加焦糖色。抖音塑料桶金黄酱酒多为新酒+人工色素冒充年份。',views:5800},
      {id:'klg_042',title:'仁怀酱酒产业全景：506家获证酒厂、占全国4.6%的产能密码',category:'industry',icon:'🏭',summary:'截止2019年，仁怀市共有SC获证酒厂506家，占贵州67%、全国4.6%。一张生产许可证最高炒到668万。',views:18900},
      {id:'klg_041',title:'2026酱酒行业最新动态：调整期中的机会与挑战',category:'industry',icon:'📊',summary:'2025年行业量价利同步收缩，但2026年4月回暖信号已现。酱酒的下一波机会在哪？',views:15678},
      {id:'klg_040',title:'白酒里的中国文化：从古酒器到诗词酒令',category:'culture',icon:'🏺',summary:'酒器、酒令、酒诗——白酒承载的不仅是一杯琼浆，更是五千年华夏文明的缩影',views:10234},
      {id:'klg_039',title:'茅台之外选什么？国台、珍酒、金沙三大品牌横评',category:'tasting',icon:'⚖️',summary:'飞天虽好但太难买。国台、珍酒、金沙摘要，谁是茅台之外最值得买的酱酒？',views:13456},
      {id:'klg_038',title:'年轻人喝白酒吗？2026白酒消费趋势报告',category:'industry',icon:'👥',summary:'即时零售渠道年轻人白酒下单率超60%。低度化、小瓶装、情绪价值成新趋势',views:8765},
      {id:'klg_037',title:'酱酒电商全渠道解析：i茅台、抖音、私域怎么玩',category:'industry',icon:'📱',summary:'2025年贵州白酒线上销售额461亿元。i茅台、抖音直播、私域运营已成酱酒营销三大引擎',views:9876},
      {id:'klg_036',title:'中国白酒八大核心产区：一张图看懂好酒在哪里',category:'industry',icon:'🗺️',summary:'从遵义到宜宾，从吕梁到宿迁，八大白酒产区各自有什么特色和代表品牌？',views:11234},
      {id:'klg_035',title:'走进茅台酒厂：全球市值最高酒企的秘密',category:'industry',icon:'🏛️',summary:'从三家烧房到全球市值最高的酒企，茅台酒厂的发展史就是一部中国民族工业的奋斗史',views:16789},
      {id:'klg_034',title:'赤水河生态保护：保障酱酒产业的\'生命线\'',category:'industry',icon:'🌿',summary:'赤水河是酱酒的母亲河，保护好这条河就是保护酱酒产业的未来',views:8765},
      {id:'klg_033',title:'酱酒新国标解读：对消费者意味着什么',category:'industry',icon:'📋',summary:'2026年实施的酱酒新国标明确坤沙工艺标准，淘汰不合规企业，对消费者是一大利好',views:11234},
      {id:'klg_032',title:'茅台酒为什么这么贵？解密\'液体黄金\'的价值密码',category:'industry',icon:'💰',summary:'一瓶飞天茅台官方售价1499元，市场价格却高达2500+。这背后的经济学逻辑是什么？',views:18765},
      {id:'klg_031',title:'茅台的国际化之路：从巴拿马金奖到全球品牌',category:'industry',icon:'🌍',summary:'茅台酒出口40亿美元+，遍布100多个国家。从1915年金奖到今天的全球品牌，茅台的出海之路',views:8765},
      {id:'klg_030',title:'i茅台：一瓶酒的数字化革命',category:'industry',icon:'📱',summary:'i茅台APP上线以来，贡献营收超300亿元。这是传统白酒行业的数字化转型标杆',views:9876},
      {id:'klg_029',title:'2025年酱酒行业格局：从\'一超多强\'到\'群雄逐鹿\'',category:'industry',icon:'📈',summary:'茅台一骑绝尘，习酒郎酒紧随其后，国台金沙加速追赶——解读酱酒行业最新竞争格局',views:12345},
      {id:'klg_028',title:'酱酒的健康密码：为什么说\'适量饮用酱酒有益健康\'',category:'tasting',icon:'💚',summary:'酱酒经过五年以上储存，有害物质大幅减少，但\'有益健康\'的前提是适量饮用',views:13567},
      {id:'klg_027',title:'选购酱酒的5个黄金法则：从入门到精通',category:'tasting',icon:'🛒',summary:'面对琳琅满目的酱酒产品，如何辨别优劣？5个实用法则帮你轻松选好酒',views:13456},
      {id:'klg_026',title:'酱酒与美食的搭配艺术',category:'tasting',icon:'🍽️',summary:'美酒配美食，快乐似神仙。酱酒与中式菜肴的搭配是一门大学问',views:10234},
      {id:'klg_025',title:'酱酒收藏指南：什么样的酱酒值得收藏？',category:'tasting',icon:'🏆',summary:'从品牌、年份、稀缺性、品相四个维度，教你判断一瓶酱酒的收藏价值',views:14567},
      {id:'klg_024',title:'茅台酒产品体系全解析：飞天、生肖、精品、年份酒的定位与区别',category:'tasting',icon:'🏷️',summary:'一张图看懂茅台酒完整产品矩阵：从飞天到年份酒，从生肖到纪念酒，各自定位和使用场景',views:17890},
      {id:'klg_023',title:'酱酒年份指南：从3年到80年，不同年份的酱酒有什么不同',category:'tasting',icon:'📅',summary:'1997年起茅台推出年份酒系列。3年、5年、10年、30年——不同年份的酱酒，口感天差地别',views:15678},
      {id:'klg_022',title:'吴晓波六步品酒法：从行家视角品鉴茅台',category:'tasting',icon:'🍷',summary:'知名财经作家吴晓波分享的六步品酒法，从漱口到定论，一套完整的品鉴流程',views:12456},
      {id:'klg_021',title:'茅台官方品鉴四式：这才是正确的品酒方式',category:'tasting',icon:'👁️',summary:'来自茅台官方认证的\'品鉴四式\'：看、闻、尝、格，教你像专业人士一样品鉴茅台酒',views:16789},
      {id:'klg_020',title:'酱酒与其他香型的区别：一张表看懂中国白酒',category:'craft',icon:'📋',summary:'酱香、浓香、清香、米香——中国白酒四大基础香型的特点、工艺和代表产品对比',views:14567},
      {id:'klg_019',title:'酱酒酿造中的科技密码',category:'craft',icon:'🔬',summary:'从微生物组学到智能制造，现代科技正在赋能千年传统工艺，让酱酒品质更稳定',views:7890},
      {id:'klg_018',title:'从一粒粮到一滴酒：酱酒生产全过程',category:'craft',icon:'🏭',summary:'一瓶酱酒的诞生，需要经历30多道工序、160多个工艺环节，耗时至少5年',views:16789},
      {id:'klg_017',title:'大曲的秘密：酱酒风味的主要来源',category:'craft',icon:'🫙',summary:'\'曲为酒之骨\'。酱酒用曲量高达原料的100%，高温大曲是酱香风味的主要来源',views:9876},
      {id:'klg_016',title:'石窖发酵：酱酒的摇篮',category:'craft',icon:'🏛️',summary:'酱酒发酵必须用石窖，而非泥窖。石窖内壁附着的窖泥中藏着丰富的微生物群落',views:9876},
      {id:'klg_015',title:'勾调艺术：酱酒的画龙点睛之笔',category:'craft',icon:'🎨',summary:'勾调不是\'兑水\'，而是将七轮次基酒与不同年份老酒精心组合的高超技艺',views:14567},
      {id:'klg_014',title:'坤沙、翻沙、碎沙、窜沙：酱酒的四种工艺等级',category:'craft',icon:'📊',summary:'正确的酱酒等级排列：坤沙第一 > 翻沙第二 > 碎沙第三 > 窜沙第四。翻沙是坤沙的延续，碎沙工艺完全不同',views:16789},
      {id:'klg_013',title:'七轮次取酒：每一轮都有独特风味',category:'craft',icon:'🍷',summary:'七轮次取酒是酱酒工艺的精华。每一轮次的酒都有各自不可替代的风味特点',views:12456},
      {id:'klg_012',title:'四高两长：酱酒工艺的核心特点',category:'craft',icon:'🔥',summary:'高温制曲、高温堆积、高温发酵、高温馏酒——\'四高\'工艺造就了酱酒独一无二的风味',views:13456},
      {id:'klg_011',title:'12987工艺详解：酱酒酿造的核心密码',category:'craft',icon:'📖',summary:'一年周期、两次投料、九次蒸煮、八次发酵、七次取酒——完整解析坤沙酱酒工艺',views:18765},
      {id:'klg_010',title:'中国酱酒产区地图：认识核心产区',category:'culture',icon:'🗺️',summary:'从茅台镇到二郎镇，从仁怀到古蔺，一张图看懂中国酱酒核心产区的分布与特色',views:14567},
      {id:'klg_009',title:'茅台玖章：一部酱酒文化的百科全书',category:'culture',icon:'📖',summary:'\'茅台玖章\'是茅台集团倾力打造的企业文化体系，系统性梳理了茅台的历史、文化、精神与使命',views:13567},
      {id:'klg_008',title:'茅台酒节：千年祭祀传统的现代传承',category:'culture',icon:'🏮',summary:'每年重阳时节，茅台镇举行盛大的祭酒仪式，感恩天地、敬拜先贤，传承千年酿酒文化',views:7890},
      {id:'klg_007',title:'陶坛储酒：时间的艺术，岁月的魔法',category:'culture',icon:'⏳',summary:'酱酒必须用陶坛储存三年以上。陶坛的微孔结构让酒液\'呼吸\'，在岁月中完成华丽蜕变',views:10567},
      {id:'klg_006',title:'红缨子高粱：酱酒的核心秘密',category:'culture',icon:'🌾',summary:'这种不起眼的小红高粱，支链淀粉含量高达88%，是酿造顶级酱酒的唯一选择',views:8765},
      {id:'klg_005',title:'茅台镇：不可复制的微生物王国',category:'culture',icon:'🔬',summary:'茅台核心产区已发现1946种微生物，两株全新菌种被命名为\'石窖梭菌\'和\'茅台梭菌\'',views:9876},
      {id:'klg_004',title:'赤水河：一条流淌着美酒的传奇河流',category:'culture',icon:'🌊',summary:'全长436.5公里的赤水河，是中国唯一未被污染的长江一级支流，孕育了中国最顶级的酱酒',views:11678},
      {id:'klg_003',title:'重阳下沙：开启一年的酿酒之旅',category:'culture',icon:'🍂',summary:'重阳时节，赤水河清澈见底，红缨子高粱正值成熟。下沙仪式宣告新一年酿酒季的正式开始',views:10234},
      {id:'klg_002',title:'端午制曲：酱酒酿造的第一道神秘工序',category:'culture',icon:'🌾',summary:'端午时节，茅台镇的踩曲姑娘们开始了酱酒酿造的第一步——制曲。这不仅是工艺，更是文化传承',views:12345},
      {id:'klg_001',title:'酱酒历史溯源：从远古到现代的千年传承',category:'culture',icon:'📜',summary:'深入探索酱酒的起源与发展，从汉武帝枸酱酒到巴拿马金奖的传奇故事',views:15678},
      {id:'klg_048',title:'白酒已死，再无超级大单品？——春糖会后的行业思考',category:'industry',icon:'💡',summary:'白酒行业品牌格局固化，超级大单品时代落幕。新品牌出路在细分赛道、区域深耕和私域运营。',views:9100},
      {id:'klg_044',title:'1399元的拼多多茅台，凭啥敢卖？深度拆解百亿补贴的茅台玩法',category:'industry',icon:'🛒',summary:'拼多多常年1399元飞天茅台三人团，比官方指导价还便宜100元。是平台真补贴还是另有猫腻？',views:7200},
      {id:'klg_046',title:'仁怀酱香酒酒业：行业调整中的稳产提质样本',category:'industry',icon:'🏭',summary:'国有控股酒企仁怀酱香酒酒业年产能8000吨，行业调整期坚持稳产提质+线上营销双轮驱动。',views:4500},
      {id:'klg_047',title:'春糖会现场直击：茅台展位火爆，排长队买1L装飞天',category:'industry',icon:'🎪',summary:'第114届春糖会茅台展位人气爆棚，1L装飞天茅台排队抢购，头部品牌虹吸效应明显。',views:6300},
      {id:'klg_045',title:'段永平最新发声：茅台供不应求将持续三年以上',category:'industry',icon:'💰',summary:'知名投资人段永平在雪球分享对茅台看法：供需矛盾短期难解，存酒可能比买茅台股票更划算。',views:8500},
      {id:'klg_049',title:'茅台代总经理王莉回应：茅台是否再次提价？',category:'industry',icon:'🎤',summary:'茅台代总经理王莉在业绩说明会上回应提价问题、代售模式、系列酒战略定位等热点话题。',views:0},
      {id:'klg_050',title:'飞天连涨！茅台5月行情全线上涨，市场释放回暖信号',category:'tasting',icon:'📈',summary:'5月中旬飞天茅台行情持续上涨，原箱突破1650元，散瓶1550元，市场信心回暖。',views:0},
      {id:'klg_051',title:'段永平：茅台年销量1亿瓶也远未饱和',category:'industry',icon:'💬',summary:'知名投资人段永平再次发声：茅台需求巨大，年销量1亿瓶也远未饱和。',views:0},
      {id:'klg_052',title:'茅台全面向C端：三场奔赴，年轻、在地与劳动',category:'industry',icon:'🔄',summary:'茅台从传统渠道商模式向C端消费者运营转型，聚焦年轻化、在地化和劳动价值三大方向。',views:0},
      {id:'klg_053',title:'江浙沪茅台市场工作会：一季度执行率已达全年1/3',category:'industry',icon:'🗺️',summary:'江浙沪市场省区及渠道商一季度执行率已达全年1/3，茅台核心市场表现稳健。',views:0},
      {id:'klg_054',title:'警惕坤沙伪概念：大曲坤沙是行业营销话术，根本不是官方术语',category:'craft',icon:'⚠️',summary:'酒业深度观察：行业权威典籍《白酒生产技术全书》中没有\'大曲坤沙\'一说，正规教材只有\'大曲酱香\'。坤沙本质是市场炒作出来的伪概念。',views:0},
      {id:'klg_055',title:'人民日报看茅台：市场化发展与社会责任同频共振',category:'industry',icon:'📰',summary:'《人民日报》深度报道：茅台以品质为基、数字溯源、i茅台重构渠道、带动12万户农户增收16.4亿元，2026年一季度i茅台新增用户近1400万。',views:0},
      {id:'klg_056',title:'茅台董事长陈华莫干山演讲：与时代对话，焕新民族品牌生命力',category:'industry',icon:'🎯',summary:'茅台集团董事长陈华在世界品牌莫干山大会发表演讲，从产品、创新、文化、责任四维度阐述茅台的品牌焕新路径。',views:0},
      {id:'klg_057',title:'茅台1935·寻道中国第四季走进长沙：顺天应时，共赴山河',category:'culture',icon:'🏮',summary:'茅台1935寻道中国第四季走进星城长沙，沿二十四节气脉络，在岳麓书院和恰同学少年广场展开文化寻道之旅。',views:0},
]
  } finally {
    loading.value = false
  }
}

onMounted(fetchData)
</script>

<style scoped>
.article-list {
  background: #fff;
  border-radius: 10px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  overflow: hidden;
}
.article-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 13px 18px;
  border-bottom: 1px solid #f5f5f5;
  text-decoration: none;
  color: inherit;
  transition: background 0.15s;
}
.article-row:last-child { border-bottom: none; }
.article-row:hover { background: #faf8f5; }
.a-icon { font-size: 26px; width: 36px; text-align: center; flex-shrink: 0; }
.a-body { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; }
.a-title { font-size: 14px; font-weight: 600; color: #333; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.a-summary { font-size: 12px; color: #999; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.a-meta { font-size: 11px; color: #bbb; flex-shrink: 0; white-space: nowrap; }
</style>
