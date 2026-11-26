with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

old_scroll = """  ///============= Scroll To Top =============\\\\\\
  var scrollPath = document.querySelector(".scroll-up path");
  var pathLength = scrollPath.getTotalLength();
  scrollPath.style.transition = scrollPath.style.WebkitTransition = "none";
  scrollPath.style.strokeDasharray = pathLength + " " + pathLength;
  scrollPath.style.strokeDashoffset = pathLength;
  scrollPath.getBoundingClientRect();
  scrollPath.style.transition = scrollPath.style.WebkitTransition =
    "stroke-dashoffset 10ms linear";
  var updatescroll = function () {
    var scroll = $(window).scrollTop();
    var height = $(document).height() - $(window).height();
    var scroll = pathLength - (scroll * pathLength) / height;
    scrollPath.style.strokeDashoffset = scroll;
  };
  updatescroll();
  $(window).scroll(updatescroll);
  var offset = 50;
  var duration = 950;
  jQuery(window).on("scroll", function () {
    if (jQuery(this).scrollTop() > offset) {
      jQuery(".scroll-up").addClass("active-scroll");
    } else {
      jQuery(".scroll-up").removeClass("active-scroll");
    }
  });
  jQuery(".scroll-up").on("click", function (event) {
    event.preventDefault();
    jQuery("html, body").animate(
      {
        scrollTop: 0,
      },
      duration
    );
    return false;
  });"""

new_scroll = """  ///============= Scroll To Top =============\\\\\\
  var scrollPath = document.querySelector(".scroll-up path");
  if (scrollPath) {
    var pathLength = scrollPath.getTotalLength();
    scrollPath.style.transition = scrollPath.style.WebkitTransition = "none";
    scrollPath.style.strokeDasharray = pathLength + " " + pathLength;
    scrollPath.style.strokeDashoffset = pathLength;
    scrollPath.getBoundingClientRect();
    scrollPath.style.transition = scrollPath.style.WebkitTransition =
      "stroke-dashoffset 10ms linear";
    var updatescroll = function () {
      var scroll = $(window).scrollTop();
      var height = $(document).height() - $(window).height();
      var scroll = pathLength - (scroll * pathLength) / height;
      scrollPath.style.strokeDashoffset = scroll;
    };
    updatescroll();
    $(window).scroll(updatescroll);
    var offset = 50;
    var duration = 950;
    jQuery(window).on("scroll", function () {
      if (jQuery(this).scrollTop() > offset) {
        jQuery(".scroll-up").addClass("active-scroll");
      } else {
        jQuery(".scroll-up").removeClass("active-scroll");
      }
    });
    jQuery(".scroll-up").on("click", function (event) {
      event.preventDefault();
      jQuery("html, body").animate(
        {
          scrollTop: 0,
        },
        duration
      );
      return false;
    });
  }"""

if old_scroll in text:
    text = text.replace(old_scroll, new_scroll)
    with open('js/custom.js', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Safely guarded scrollPath in js/custom.js!")
else:
    print("Exact old_scroll block not found")
