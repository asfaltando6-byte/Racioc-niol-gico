/* Meta Pixel: one PageView per document load, no click or conversion events. */
(function(window,document){
  'use strict';
  if(window.__logicVisualPageViewInitialized)return;
  window.__logicVisualPageViewInitialized=true;
  if(!window.fbq){
    const fbq=window.fbq=function(){fbq.callMethod?fbq.callMethod.apply(fbq,arguments):fbq.queue.push(arguments)};
    if(!window._fbq)window._fbq=fbq;
    fbq.push=fbq;fbq.loaded=true;fbq.version='2.0';fbq.queue=[];
    const script=document.createElement('script');
    script.async=true;script.src='https://connect.facebook.net/en_US/fbevents.js';
    const first=document.getElementsByTagName('script')[0];
    first.parentNode.insertBefore(script,first);
  }
  window.fbq.disablePushState=true;
  window.fbq('set','autoConfig',false,'1460916306180181');
  window.fbq('init','1460916306180181');
  window.fbq('trackSingle','1460916306180181','PageView');
})(window,document);
