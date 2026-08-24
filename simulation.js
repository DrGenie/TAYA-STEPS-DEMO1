/* TAYA synthetic demonstration utilities. No external dependencies. */
window.TAYASim = (() => {
  const logistic = x => 1 / (1 + Math.exp(-x));
  const clamp = (x,a,b) => Math.min(b,Math.max(a,x));
  const pct = (x,d=1) => `${(Number(x)*100).toFixed(d)}%`;
  const money = x => new Intl.NumberFormat('en-AU',{style:'currency',currency:'AUD',maximumFractionDigits:0}).format(Number(x)||0);
  const num = (x,d=0) => new Intl.NumberFormat('en-AU',{maximumFractionDigits:d,minimumFractionDigits:d}).format(Number(x)||0);
  function utility(config, coefs){
    let v = Number(coefs.intercept_accept || 0);
    v += Number(coefs.wait[config.wait] || 0);
    v += Number(coefs.mode[config.mode] || 0);
    v += Number(coefs.provider[config.provider] || 0);
    v += Number(coefs.parent[config.parent] || 0);
    v += Number(coefs.contacts[String(config.contacts)] ?? coefs.contacts[config.contacts] ?? 0);
    v += Number(coefs.cost_per_25 || 0) * (Number(config.cost || 0)/25);
    return v;
  }
  function predict(config, params){
    return {
      youth: logistic(utility(config, params.youth_coefficients)),
      parent: logistic(utility(config, params.parent_coefficients))
    };
  }
  function expectedStarterRate(pred, rule='conservative'){
    if(rule==='independence') return pred.youth*pred.parent;
    if(rule==='average') return (pred.youth+pred.parent)/2;
    return Math.min(pred.youth,pred.parent);
  }
  function resourceModel(config, pop, assumptions={}){
    const first=Number(assumptions.firstMinutes ?? 30);
    const brief=Number(assumptions.briefMinutes ?? 15);
    const review=Number(assumptions.reviewMinutes ?? 30);
    const hourly=Number(assumptions.hourlyCost ?? 95);
    const markup=Number(assumptions.markup ?? 25)/100;
    const starters=Number(assumptions.starters ?? pop);
    const directMinsPerStarter=first + Number(config.contacts||0)*brief + review;
    const directHours=starters*directMinsPerStarter/60;
    const loadedHours=directHours*(1+markup);
    const directCost=loadedHours*hourly;
    return {directMinsPerStarter,directHours,loadedHours,directCost,fte:loadedHours/(38*52)};
  }
  function study3Capacity(params, config=params.study3_selected_demo_configuration){
    const t=params.study3_time_assumptions_minutes;
    const assessmentHours=100*Number(t.eligibility_safety_assessment)/60;
    const supportHours=80*(Number(t.first_orientation_contact)+Number(config.contacts)*Number(t.brief_engagement_contact)+Number(t.six_week_review))/60;
    const direct=assessmentHours+supportHours;
    const withDoc=direct*(1+Number(t.documentation_supervision_markup_pct)/100);
    const total=withDoc*(1+Number(t.contingency_markup_pct)/100);
    return {assessmentHours,supportHours,direct,withDoc,total,available:Number(params.study3_demo_available_taya_hours)};
  }
  function coefImportance(coefs){
    const out={};
    ['wait','mode','provider','parent','contacts'].forEach(k=>{
      const vals=Object.values(coefs[k]).map(Number); out[k]=Math.max(...vals)-Math.min(...vals);
    });
    out.cost=Math.abs(Number(coefs.cost_per_25))*6; // range 0 to $150 = six $25 increments
    const total=Object.values(out).reduce((a,b)=>a+b,0)||1;
    Object.keys(out).forEach(k=>out[k]=out[k]/total);
    return out;
  }
  return {logistic,clamp,pct,money,num,utility,predict,expectedStarterRate,resourceModel,study3Capacity,coefImportance};
})();
