"""مولّد تلقائياً — مكتبة twython لـ APL.

مكتبة twython للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية twython، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TWYTHON_FUNCS = {
    "تويثون_ابي_تويثون": "twython.api.Twython",
    "تويثون_ابي_تويثون_احذف": "twython.api.Twython.delete",
    "تويثون_ابي_تويثون_بوست": "twython.api.Twython.post",
    "تويثون_ابي_تويثون_جلب": "twython.api.Twython.get",
    "تويثون_ابي_تويثون_جلب_اوثوريزيد_توكينس": "twython.api.Twython.get_authorized_tokens",
    "تويثون_ابي_تويثون_جلب_اوثينتيكاتيون_توكينس": "twython.api.Twython.get_authentication_tokens",
    "تويثون_ابي_تويثون_جلب_لاستفونكتيون_هيدير": "twython.api.Twython.get_lastfunction_header",
    "تويثون_ابي_تويثون_ريكويست": "twython.api.Twython.request",
    "تويثون_ابي_تويثون_سيرتش_جين": "twython.api.Twython.search_gen",
    "تويثون_ابي_تويثون_كورسور": "twython.api.Twython.cursor",
    "تويثون_ابي_تويثون_كونستروكت_ابي_ورل": "twython.api.Twython.construct_api_url",
    "تويثون_ابي_تويثون_هتمل_فور_تويت": "twython.api.Twython.html_for_tweet",
    "تويثون_ابي_تويثون_وبتين_اكسيس_توكين": "twython.api.Twython.obtain_access_token",
    "تويثون_ابي_تويثون_ونيكود_2_وتف_8": "twython.api.Twython.unicode2utf8",
    "تويثون_ابي_تويثون_ينكود": "twython.api.Twython.encode",
    "تويثون_ادفيسوري_تويثون_ديبريكاتيون_وارنينج": "twython.advisory.TwythonDeprecationWarning",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع": "twython.streaming.types.TwythonStreamerTypes",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع_ستاتوسيس": "twython.streaming.types.TwythonStreamerTypesStatuses",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع_ستاتوسيس_ديناميك_صفّي": "twython.streaming.types.TwythonStreamerTypesStatuses.dynamic_filter",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع_ستاتوسيس_صفّي": "twython.streaming.types.TwythonStreamerTypesStatuses.filter",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع_ستاتوسيس_ضبط_ديناميك_صفّي": "twython.streaming.types.TwythonStreamerTypesStatuses.set_dynamic_filter",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع_ستاتوسيس_عينة": "twython.streaming.types.TwythonStreamerTypesStatuses.sample",
    "تويثون_ستريمينج_أنواع_تويثون_ستريمير_أنواع_ستاتوسيس_فيريهوس": "twython.streaming.types.TwythonStreamerTypesStatuses.firehose",
    "تويثون_ستريمينج_ابي_تويثون_ستريمير": "twython.streaming.api.TwythonStreamer",
    "تويثون_ستريمينج_ابي_تويثون_ستريمير_ديسكونيكت": "twython.streaming.api.TwythonStreamer.disconnect",
    "تويثون_ستريمينج_ابي_تويثون_ستريمير_عند_خطأ": "twython.streaming.api.TwythonStreamer.on_error",
    "تويثون_ستريمينج_ابي_تويثون_ستريمير_عند_سوكسيس": "twython.streaming.api.TwythonStreamer.on_success",
    "تويثون_ستريمينج_ابي_تويثون_ستريمير_عند_مهلة": "twython.streaming.api.TwythonStreamer.on_timeout",
    "تويثون_يكسيبتيونس_تويثون_اوث_خطأ": "twython.exceptions.TwythonAuthError",
    "تويثون_يكسيبتيونس_تويثون_تدفق_خطأ": "twython.exceptions.TwythonStreamError",
    "تويثون_يكسيبتيونس_تويثون_خطأ": "twython.exceptions.TwythonError",
    "تويثون_يكسيبتيونس_تويثون_معدل_حد_خطأ": "twython.exceptions.TwythonRateLimitError",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين": "twython.endpoints.EndpointsMixin",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_أضف_قائمة_ميمبير": "twython.endpoints.EndpointsMixin.add_list_member",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_بلاك": "twython.endpoints.EndpointsMixin.create_place",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_بلوك": "twython.endpoints.EndpointsMixin.create_block",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_سافيد_سيرتش": "twython.endpoints.EndpointsMixin.create_saved_search",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_فافوريت": "twython.endpoints.EndpointsMixin.create_favorite",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_فريندشيب": "twython.endpoints.EndpointsMixin.create_friendship",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_قائمة": "twython.endpoints.EndpointsMixin.create_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_قائمة_ميمبيرس": "twython.endpoints.EndpointsMixin.create_list_members",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_موت": "twython.endpoints.EndpointsMixin.create_mute",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_إنشاء_ميتاداتا": "twython.endpoints.EndpointsMixin.create_metadata",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_احذف_بروفيل_بانير": "twython.endpoints.EndpointsMixin.remove_profile_banner",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_احذف_قائمة": "twython.endpoints.EndpointsMixin.delete_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_احذف_قائمة_ميمبير": "twython.endpoints.EndpointsMixin.delete_list_member",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_احذف_قائمة_ميمبيرس": "twython.endpoints.EndpointsMixin.delete_list_members",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_اعكس_جيوكود": "twython.endpoints.EndpointsMixin.reverse_geocode",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ابليكاتيون_معدل_حد_ستاتوس": "twython.endpoints.EndpointsMixin.get_application_rate_limit_status",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_افيلابل_تريندس": "twython.endpoints.EndpointsMixin.get_available_trends",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_اكاونت_سيتينجس": "twython.endpoints.EndpointsMixin.get_account_settings",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_اوتجوينج_فريندشيب_يدس": "twython.endpoints.EndpointsMixin.get_outgoing_friendship_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_بروفيل_بانير_سيزيس": "twython.endpoints.EndpointsMixin.get_profile_banner_sizes",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_بريفاسي_بوليسي": "twython.endpoints.EndpointsMixin.get_privacy_policy",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_بلاك_تريندس": "twython.endpoints.EndpointsMixin.get_place_trends",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_توس": "twython.endpoints.EndpointsMixin.get_tos",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_تويتير_كونفيجوراتيون": "twython.endpoints.EndpointsMixin.get_twitter_configuration",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_جيو_معلومات": "twython.endpoints.EndpointsMixin.get_geo_info",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ديريكت_ميساج": "twython.endpoints.EndpointsMixin.get_direct_message",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ديريكت_ميساجيس": "twython.endpoints.EndpointsMixin.get_direct_messages",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ريتويتس": "twython.endpoints.EndpointsMixin.get_retweets",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ريتويتيرس_يدس": "twython.endpoints.EndpointsMixin.get_retweeters_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_سافيد_سيرتشيس": "twython.endpoints.EndpointsMixin.get_saved_searches",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_سبيسيفيك_قائمة": "twython.endpoints.EndpointsMixin.get_specific_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_سوبورتيد_لانجواجيس": "twython.endpoints.EndpointsMixin.get_supported_languages",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_سيميلار_بلاسيس": "twython.endpoints.EndpointsMixin.get_similar_places",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_سينت_ميساجيس": "twython.endpoints.EndpointsMixin.get_sent_messages",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_فافوريتيس": "twython.endpoints.EndpointsMixin.get_favorites",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_فريندس_قائمة": "twython.endpoints.EndpointsMixin.get_friends_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_فريندس_يدس": "twython.endpoints.EndpointsMixin.get_friends_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_فولويرس_قائمة": "twython.endpoints.EndpointsMixin.get_followers_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_فولويرس_يدس": "twython.endpoints.EndpointsMixin.get_followers_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_قائمة_ستاتوسيس": "twython.endpoints.EndpointsMixin.get_list_statuses",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_قائمة_سوبسكريبتيونس": "twython.endpoints.EndpointsMixin.get_list_subscriptions",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_قائمة_سوبسكريبيرس": "twython.endpoints.EndpointsMixin.get_list_subscribers",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_قائمة_ميمبيرس": "twython.endpoints.EndpointsMixin.get_list_members",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_قائمة_ميمبيرشيبس": "twython.endpoints.EndpointsMixin.get_list_memberships",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_كلوسيست_تريندس": "twython.endpoints.EndpointsMixin.get_closest_trends",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_كونتريبوتورس": "twython.endpoints.EndpointsMixin.get_contributors",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_كونتريبوتيس": "twython.endpoints.EndpointsMixin.get_contributees",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_مينتيونس_تيميلين": "twython.endpoints.EndpointsMixin.get_mentions_timeline",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_هوم_تيميلين": "twython.endpoints.EndpointsMixin.get_home_timeline",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_وسير_تيميلين": "twython.endpoints.EndpointsMixin.get_user_timeline",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_وسير_سوجيستيونس": "twython.endpoints.EndpointsMixin.get_user_suggestions",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_وسير_سوجيستيونس_حسب_سلوج": "twython.endpoints.EndpointsMixin.get_user_suggestions_by_slug",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_وسير_سوجيستيونس_ستاتوسيس_حسب_سلوج": "twython.endpoints.EndpointsMixin.get_user_suggestions_statuses_by_slug",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_وسير_يدس_من_بلوكيد_ريتويتس": "twython.endpoints.EndpointsMixin.get_user_ids_of_blocked_retweets",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ويمبيد_تويت": "twython.endpoints.EndpointsMixin.get_oembed_tweet",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_جلب_ينكومينج_فريندشيب_يدس": "twython.endpoints.EndpointsMixin.get_incoming_friendship_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_اكاونت_سيتينجس": "twython.endpoints.EndpointsMixin.update_account_settings",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_بروفيل": "twython.endpoints.EndpointsMixin.update_profile",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_بروفيل_باكجراوند_يماج": "twython.endpoints.EndpointsMixin.update_profile_background_image",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_بروفيل_بانير_يماج": "twython.endpoints.EndpointsMixin.update_profile_banner_image",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_بروفيل_كولورس": "twython.endpoints.EndpointsMixin.update_profile_colors",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_بروفيل_يماج": "twython.endpoints.EndpointsMixin.update_profile_image",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_ديليفيري_سيرفيك": "twython.endpoints.EndpointsMixin.update_delivery_service",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_ستاتوس": "twython.endpoints.EndpointsMixin.update_status",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_ستاتوس_ويث_ميديا": "twython.endpoints.EndpointsMixin.update_status_with_media",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_فريندشيب": "twython.endpoints.EndpointsMixin.update_friendship",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_حدّث_قائمة": "twython.endpoints.EndpointsMixin.update_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_بلوك": "twython.endpoints.EndpointsMixin.destroy_block",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_ديريكت_ميساج": "twython.endpoints.EndpointsMixin.destroy_direct_message",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_سافيد_سيرتش": "twython.endpoints.EndpointsMixin.destroy_saved_search",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_ستاتوس": "twython.endpoints.EndpointsMixin.destroy_status",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_فافوريت": "twython.endpoints.EndpointsMixin.destroy_favorite",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_فريندشيب": "twython.endpoints.EndpointsMixin.destroy_friendship",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ديستروي_موت": "twython.endpoints.EndpointsMixin.destroy_mute",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ريبورت_سبام": "twython.endpoints.EndpointsMixin.report_spam",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ريتويت": "twython.endpoints.EndpointsMixin.retweet",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ريتويتيد_من_مي": "twython.endpoints.EndpointsMixin.retweeted_of_me",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_سوبسكريب_إلى_قائمة": "twython.endpoints.EndpointsMixin.subscribe_to_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_سيرتش": "twython.endpoints.EndpointsMixin.search",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_سيرتش_جيو": "twython.endpoints.EndpointsMixin.search_geo",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_سيرتش_وسيرس": "twython.endpoints.EndpointsMixin.search_users",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_سيند_ديريكت_ميساج": "twython.endpoints.EndpointsMixin.send_direct_message",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_شو_سافيد_سيرتش": "twython.endpoints.EndpointsMixin.show_saved_search",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_شو_ستاتوس": "twython.endpoints.EndpointsMixin.show_status",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_شو_فريندشيب": "twython.endpoints.EndpointsMixin.show_friendship",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_شو_ليستس": "twython.endpoints.EndpointsMixin.show_lists",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_شو_وسير": "twython.endpoints.EndpointsMixin.show_user",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_شو_ونيد_ليستس": "twython.endpoints.EndpointsMixin.show_owned_lists",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_فيريفي_كريدينتيالس": "twython.endpoints.EndpointsMixin.verify_credentials",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_قائمة_بلوك_يدس": "twython.endpoints.EndpointsMixin.list_block_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_قائمة_بلوكس": "twython.endpoints.EndpointsMixin.list_blocks",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_قائمة_موت_يدس": "twython.endpoints.EndpointsMixin.list_mute_ids",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_قائمة_موتيس": "twython.endpoints.EndpointsMixin.list_mutes",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_لوكوب_ستاتوس": "twython.endpoints.EndpointsMixin.lookup_status",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_لوكوب_فريندشيبس": "twython.endpoints.EndpointsMixin.lookup_friendships",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_لوكوب_وسير": "twython.endpoints.EndpointsMixin.lookup_user",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_هل_قائمة_سوبسكريبير": "twython.endpoints.EndpointsMixin.is_list_subscriber",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_هل_قائمة_ميمبير": "twython.endpoints.EndpointsMixin.is_list_member",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_وبلود_فيديو": "twython.endpoints.EndpointsMixin.upload_video",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_وبلود_ميديا": "twython.endpoints.EndpointsMixin.upload_media",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ونسوبسكريب_فروم_قائمة": "twython.endpoints.EndpointsMixin.unsubscribe_from_list",
    "تويثون_يندبوينتس_يندبوينتس_ميكسين_ينفاليدات_توكين": "twython.endpoints.EndpointsMixin.invalidate_token",
}

TWYTHON_CONSTS = {
}

IMPORT_MODULES = ['twython', 'twython.advisory', 'twython.api', 'twython.endpoints', 'twython.exceptions', 'twython.streaming.api', 'twython.streaming.types']
IMPORT_CHECK = r"(?<![\w.])(?:twython)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TWYTHON_HELP = [
    "# twython - مكتبة twython للغة APL",
]

_TWYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _twython_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TWYTHON_CONSTS:
        return TWYTHON_CONSTS[word]
    if word in TWYTHON_FUNCS:
        return TWYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TWYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TWYTHON_TOKEN.sub(_twython_replace, text)
