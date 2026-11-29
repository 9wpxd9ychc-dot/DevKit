/** Scheduled Worker example: emits a structured log entry on each cron run. */
export default {
  async scheduled(controller, env, ctx) {
    ctx.waitUntil(Promise.resolve().then(() => console.log(JSON.stringify({ event: 'scheduled_run', scheduledTime: controller.scheduledTime }))));
  },
};
